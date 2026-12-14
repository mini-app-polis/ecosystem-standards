"""Unit tests for scripts/generate_reviewer_instructions.py (ADR-0019).

The reviewer instruction file is generated from the portable coding
standards: deterministic, stale-checked in CI, and carried in the compiled
catalog. Nothing here touches the network.

Run with:
    python3 -m unittest discover -s tests/unit -v
"""

from __future__ import annotations

import copy
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import catalog_sources  # noqa: E402
import compile_catalog  # noqa: E402
import fleet_terms  # noqa: E402
import generate_reviewer_instructions as gen  # noqa: E402

REAL_INDEX = catalog_sources.load_index()


def _rule(rule_id: str, **extra: Any) -> dict[str, Any]:
    rule: dict[str, Any] = {
        "id": rule_id,
        "title": f"{rule_id} title",
        "status": "convention",
        "dimension": "structural_conformance",
        "severity": "WARN",
        "description": "What the rule\n  asks for.",
        "checkable": True,
        "check_notes": "LLM CHECK.\nRead the changed code.",
    }
    rule.update(extra)
    return rule


class Render(unittest.TestCase):
    def test_no_rules_says_so(self) -> None:
        text = gen.render([])
        self.assertIn("No rules yet.", text)
        self.assertTrue(text.startswith("# Reviewer instructions"))

    def test_rules_are_written_with_scope_and_check(self) -> None:
        text = gen.render(
            [_rule("CODE-001"), _rule("CODE-002", paths=["src/**/*.py", "tests/**"])]
        )
        self.assertIn("### CODE-001 — CODE-001 title", text)
        self.assertIn("- Severity: WARN (convention)", text)
        self.assertIn("- Applies to: every file", text)
        self.assertIn("- Applies to: `src/**/*.py`, `tests/**`", text)
        self.assertIn("What the rule asks for.", text)
        self.assertIn("How to check: LLM CHECK. Read the changed code.", text)
        self.assertNotIn("No rules yet.", text)

    def test_output_is_deterministic(self) -> None:
        rules = [_rule("CODE-002"), _rule("CODE-001")]
        self.assertEqual(gen.render(rules), gen.render(list(rules)))


class FixtureRepo(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "standards").mkdir()
        (self.root / "coding-standards").mkdir()
        self.index = copy.deepcopy(REAL_INDEX)
        self.index["files"] = [
            {"file": "standards/fleet.yaml", "domain": "fleet", "rule_prefix": "FLT"},
            {"file": "coding-standards/general.yaml", "domain": "coding", "rule_prefix": "CODE"},
        ]
        self.write("standards/fleet.yaml", [_rule("FLT-001")])
        self.write("coding-standards/general.yaml", [_rule("CODE-002"), _rule("CODE-001")])
        for name, value in (
            ("REPO_ROOT", self.root),
            ("STANDARDS_DIR", self.root / "standards"),
            ("CODING_STANDARDS_DIR", self.root / "coding-standards"),
        ):
            patcher = mock.patch.object(catalog_sources, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        printer = mock.patch("builtins.print")
        printer.start()
        self.addCleanup(printer.stop)

    def write(self, where: str, rules: list[dict[str, Any]]) -> None:
        (self.root / where).write_text(yaml.safe_dump({"standards": rules}))

    def test_only_coding_rules_in_id_order(self) -> None:
        self.assertEqual([r["id"] for r in gen.coding_rules()], ["CODE-001", "CODE-002"])

    def test_write_then_check_passes_and_stale_fails(self) -> None:
        out = self.root / "coding-standards" / gen.FILENAME
        self.assertEqual(gen.main(["--check"]), 1)  # missing
        self.assertEqual(gen.main([]), 0)
        first = out.read_text()
        self.assertEqual(gen.main([]), 0)
        self.assertEqual(out.read_text(), first)  # twice, identical
        self.assertEqual(gen.main(["--check"]), 0)
        self.write("coding-standards/general.yaml", [_rule("CODE-001")])
        self.assertEqual(gen.main(["--check"]), 1)

    def test_compiled_catalog_carries_the_instructions(self) -> None:
        with (
            mock.patch.object(compile_catalog, "load_index", return_value=self.index),
            mock.patch.object(
                compile_catalog, "load_package_json", return_value={"version": "1.0.0"}
            ),
        ):
            catalog = compile_catalog.compile_catalog()
        self.assertEqual(catalog["reviewer_instructions"], gen.render(gen.coding_rules()))
        self.assertIn("### CODE-001", catalog["reviewer_instructions"])
        self.assertNotIn("FLT-001", catalog["reviewer_instructions"])


class RealFolder(unittest.TestCase):
    def test_committed_file_is_fresh(self) -> None:
        out = catalog_sources.CODING_STANDARDS_DIR / gen.FILENAME
        self.assertEqual(out.read_text(), gen.render(gen.coding_rules()))

    def test_committed_file_has_no_fleet_terms(self) -> None:
        hits = fleet_terms.find_fleet_terms(catalog_sources.CODING_STANDARDS_DIR)
        self.assertEqual([str(h) for h in hits if h.path.name == gen.FILENAME], [])


if __name__ == "__main__":
    unittest.main()
