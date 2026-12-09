"""Unit tests for scripts/publish_catalog.py's transport handling.

``publish`` sends a catalog again, once, when the connection drops before
any answer arrives — re-sending is idempotent, and a dropped connection on
the release job otherwise leaves a released version with no catalog. These
pin which failures that covers and which it must not: an answer of any kind
is returned rather than retried, a timeout fails, and a second drop fails.

urlopen is replaced, so nothing here touches the network. The same behaviour
against real sockets is in tests/integration/test_publish_retry.py.

Run with:
    python3 -m unittest discover -s tests/unit -v
"""

from __future__ import annotations

import http.client
import io
import json
import os
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import publish_catalog  # noqa: E402
from publish_catalog import is_dropped_connection, main, publish  # noqa: E402

CATALOG = {"version": "9.9.9", "rule_count": 1, "rules": [{"id": "X-001"}]}
API = "https://api.example.test"


def _response(status: int, payload: dict) -> mock.MagicMock:
    """A urlopen result usable as a context manager."""
    response = mock.MagicMock()
    response.status = status
    response.read.return_value = json.dumps(payload).encode("utf-8")
    response.__enter__.return_value = response
    return response


def _http_error(status: int, payload: dict) -> urllib.error.HTTPError:
    body = io.BytesIO(json.dumps(payload).encode("utf-8"))
    return urllib.error.HTTPError(API, status, "refused", {}, body)


def _reset_while_sending() -> urllib.error.URLError:
    """What urllib raises when the peer resets during the upload."""
    return urllib.error.URLError(ConnectionResetError(104, "Connection reset by peer"))


class IsDroppedConnection(unittest.TestCase):
    def test_dropped_connections_are_retryable(self) -> None:
        for exc in (
            _reset_while_sending(),
            urllib.error.URLError(BrokenPipeError(32, "Broken pipe")),
            urllib.error.URLError(ConnectionAbortedError()),
            ConnectionResetError(104, "Connection reset by peer"),
            http.client.RemoteDisconnected("closed without response"),
        ):
            with self.subTest(exc=repr(exc)):
                self.assertTrue(is_dropped_connection(exc))

    def test_answers_and_other_failures_are_not(self) -> None:
        for exc in (
            _http_error(502, {}),
            urllib.error.URLError(TimeoutError("timed out")),
            TimeoutError("timed out"),
            urllib.error.URLError("[Errno -2] Name or service not known"),
            ValueError("not a transport failure"),
        ):
            with self.subTest(exc=repr(exc)):
                self.assertFalse(is_dropped_connection(exc))


@mock.patch.object(publish_catalog.time, "sleep")
@mock.patch.object(publish_catalog.urllib.request, "urlopen")
class PublishRetry(unittest.TestCase):
    def test_a_dropped_connection_is_sent_again_once(self, urlopen, sleep) -> None:
        stored = {"data": {"created": True}}
        urlopen.side_effect = [_reset_while_sending(), _response(200, stored)]

        status, payload = publish(API, "key", CATALOG)

        self.assertEqual((status, payload), (200, stored))
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once_with(publish_catalog._RETRY_DELAY_SECONDS)

    def test_the_retry_sends_the_same_request(self, urlopen, sleep) -> None:
        urlopen.side_effect = [_reset_while_sending(), _response(200, {})]

        publish(API, "key", CATALOG)

        first, second = (call.args[0] for call in urlopen.call_args_list)
        self.assertIs(first, second)
        self.assertEqual(json.loads(second.data), CATALOG)
        self.assertEqual(second.get_header("Authorization"), "Bearer key")

    def test_a_second_drop_raises(self, urlopen, sleep) -> None:
        urlopen.side_effect = [_reset_while_sending(), _reset_while_sending()]

        with self.assertRaises(urllib.error.URLError):
            publish(API, "key", CATALOG)
        self.assertEqual(urlopen.call_count, publish_catalog._ATTEMPTS)

    def test_an_error_answer_is_returned_not_retried(self, urlopen, sleep) -> None:
        refused = {"error": {"code": "unauthorized", "message": "no"}}
        urlopen.side_effect = [_http_error(401, refused)]

        self.assertEqual(publish(API, "key", CATALOG), (401, refused))
        self.assertEqual(urlopen.call_count, 1)
        sleep.assert_not_called()

    def test_a_non_json_answer_is_returned_raw(self, urlopen, sleep) -> None:
        page = io.BytesIO(b"<!DOCTYPE html>error code: 1010")
        urlopen.side_effect = [urllib.error.HTTPError(API, 403, "", {}, page)]

        status, payload = publish(API, "key", CATALOG)

        self.assertEqual(status, 403)
        self.assertIn("1010", payload["raw"])
        self.assertEqual(urlopen.call_count, 1)

    def test_a_timeout_is_not_retried(self, urlopen, sleep) -> None:
        urlopen.side_effect = [urllib.error.URLError(TimeoutError("timed out"))]

        with self.assertRaises(urllib.error.URLError):
            publish(API, "key", CATALOG)
        self.assertEqual(urlopen.call_count, 1)
        sleep.assert_not_called()


@mock.patch.object(publish_catalog.time, "sleep")
@mock.patch.object(publish_catalog.urllib.request, "urlopen")
@mock.patch.object(publish_catalog, "check_version_matches_tag", return_value=None)
@mock.patch.object(publish_catalog, "compile_catalog", return_value=CATALOG)
@mock.patch.dict(
    os.environ,
    {"KAIANO_API_BASE_URL": API, "ECOSYSTEM_STANDARDS_API_KEY": "key"},
)
class MainExitCodes(unittest.TestCase):
    def test_publishes_through_one_dropped_connection(
        self, _compile, _check, urlopen, _sleep
    ) -> None:
        urlopen.side_effect = [
            _reset_while_sending(),
            _response(200, {"data": {"created": True}}),
        ]
        self.assertEqual(main([]), 0)

    def test_two_dropped_connections_fail_the_job(
        self, _compile, _check, urlopen, _sleep
    ) -> None:
        urlopen.side_effect = [_reset_while_sending(), _reset_while_sending()]
        with mock.patch("sys.stderr", new_callable=io.StringIO) as stderr:
            self.assertEqual(main([]), 1)
        self.assertIn("publishing v9.9.9 failed", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
