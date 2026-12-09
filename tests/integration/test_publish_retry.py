"""Integration tests: publish() against a real socket that drops connections.

The unit tests replace urlopen; these run the publisher's real request over
real TCP to a local server that resets connections the way the network did
to the contract suite in CI — a reset while a catalog-sized body is still
being uploaded. A reset sends the client an RST (SO_LINGER 0 on close), so
urllib sees exactly the ConnectionResetError it saw there, not a clean
close.

Nothing leaves the machine; the server listens on 127.0.0.1.

Run with:
    python3 -m unittest discover -s tests/integration -v
"""

from __future__ import annotations

import json
import socket
import struct
import sys
import threading
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import publish_catalog  # noqa: E402
from publish_catalog import publish  # noqa: E402

#: About the size of a real compiled catalog (~400 KB), so the reset lands
#: while the client is still sending — larger than the socket buffers.
CATALOG = {
    "version": "9.9.9",
    "rule_count": 1,
    "rules": [{"id": "X-001", "text": "x" * 400_000}],
}


class FlakyApi:
    """A one-route HTTP server that resets its first ``drops`` connections.

    Every connection after those is read in full and answered with
    ``status`` and ``answer`` as JSON. ``bodies`` collects each request body
    it answered; ``connections`` counts every connection accepted.
    """

    def __init__(self, drops: int, status: int = 200, answer: dict | None = None):
        self.drops = drops
        self.status = status
        self.answer = answer if answer is not None else {"data": {"created": True}}
        self.connections = 0
        self.bodies: list[bytes] = []
        self._listener = socket.create_server(("127.0.0.1", 0))
        # Short, so the accept loop notices __exit__ promptly.
        self._listener.settimeout(0.1)
        self.url = f"http://127.0.0.1:{self._listener.getsockname()[1]}"
        self._thread = threading.Thread(target=self._serve, daemon=True)
        self._stop = False

    def __enter__(self) -> "FlakyApi":
        self._thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self._stop = True
        self._thread.join(timeout=5)
        self._listener.close()

    def _serve(self) -> None:
        while not self._stop:
            try:
                conn, _ = self._listener.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            self.connections += 1
            with conn:
                conn.settimeout(10)
                if self.connections <= self.drops:
                    self._reset(conn)
                else:
                    self._answer(conn)

    @staticmethod
    def _reset(conn: socket.socket) -> None:
        # Take a little of the request, then close with unread data and
        # linger 0 — the kernel answers with RST rather than FIN.
        conn.recv(1024)
        conn.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))

    def _answer(self, conn: socket.socket) -> None:
        data = b""
        while b"\r\n\r\n" not in data:
            chunk = conn.recv(65536)
            if not chunk:
                return
            data += chunk
        head, _, body = data.partition(b"\r\n\r\n")
        length = 0
        for line in head.split(b"\r\n")[1:]:
            name, _, value = line.partition(b":")
            if name.strip().lower() == b"content-length":
                length = int(value.strip())
        while len(body) < length:
            chunk = conn.recv(65536)
            if not chunk:
                return
            body += chunk
        self.bodies.append(body)
        payload = json.dumps(self.answer).encode("utf-8")
        conn.sendall(
            f"HTTP/1.1 {self.status} X\r\n"
            f"Content-Type: application/json\r\n"
            f"Content-Length: {len(payload)}\r\n"
            f"Connection: close\r\n\r\n".encode("ascii")
            + payload
        )


@mock.patch.object(publish_catalog, "_RETRY_DELAY_SECONDS", 0.05)
class PublishOverRealSockets(unittest.TestCase):
    def test_a_reset_mid_upload_is_sent_again_and_lands(self) -> None:
        with FlakyApi(drops=1) as api:
            status, payload = publish(api.url, "key", CATALOG)

        self.assertEqual(status, 200)
        self.assertTrue(payload["data"]["created"])
        self.assertEqual(api.connections, 2)
        self.assertEqual(len(api.bodies), 1)
        self.assertEqual(json.loads(api.bodies[0]), CATALOG)

    def test_two_resets_raise_after_two_connections(self) -> None:
        with FlakyApi(drops=2) as api:
            with self.assertRaises(Exception) as caught:
                publish(api.url, "key", CATALOG)

        self.assertTrue(
            publish_catalog.is_dropped_connection(caught.exception),
            repr(caught.exception),
        )
        self.assertEqual(api.connections, 2)
        self.assertEqual(api.bodies, [])

    def test_an_error_answer_takes_one_connection(self) -> None:
        refused = {"error": {"code": "unauthorized", "message": "no"}}
        with FlakyApi(drops=0, status=401, answer=refused) as api:
            status, payload = publish(api.url, "key", CATALOG)

        self.assertEqual((status, payload), (401, refused))
        self.assertEqual(api.connections, 1)


if __name__ == "__main__":
    unittest.main()
