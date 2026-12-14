"""Unit tests for the portable coding standards' machinery (ADR-0019).

``coding-standards/`` is loaded beside ``standards/`` by the shared loader,
so the validator and the compiler read it the same way; a rule may name the
paths it applies to; and nothing inside the folder may name the fleet. These
pin each of those, against fixtures in a temporary directory and against the
real folder.

Nothing here touches the network or calls a model.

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
import validate_catalog  # noqa: E402
from check_release_type import is_catalog_content  # noqa: E402

REAL_INDEX = catalog_sources.load_index()


def _rule(rule_id: str, **extra: Any) -> dict[str, Any]:
    """A minimal valid rule: every field index.yaml marks required."""
    rule: dict[str, Any] = {
        "id": rule_id,
        "title": f"{rule_id} title",
        "status": "convention",
        "dimension": "structural_conformance",
        "severity": "WARN",
        "description": "What the rule asks for.",
        "checkable": True,
        "check_notes": "LLM CHECK.\nRead the changed code.",
    }
    rule.update(extra)
    return rule


class _FixtureRepo(unittest.TestCase):
    """A temporary repo root with one fleet rule file and one coding-standards file."""

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "standards").mkdir()
        (self.root / "coding-standards").mkdir()
        self.index = copy.deepcopy(REAL_INDEX)
        self.index["files"] = [
            {"file": "standards/fleet.yaml", "domain": "fleet", "rule_prefix": "FLT"},
            {
                "file": "coding-standards/general.yaml",
                "domain": "coding",
                "rule_prefix": "CODE",
            },
        ]
        self.write("standards/fleet.yaml", [_rule("FLT-001")])
        self.write("coding-standards/general.yaml", [_rule("CODE-001")])
        for name, value in (
            ("REPO_ROOT", self.root),
            ("STANDARDS_DIR", self.root / "standards"),
            ("CODING_STANDARDS_DIR", self.root / "coding-standards"),
        ):
            patcher = mock.patch.object(catalog_sources, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, where: str, rules: list[dict[str, Any]]) -> None:
        (self.root / where).write_text(yaml.safe_dump({"standards": rules}))

    def problems(self) -> list[str]:
        errors = validate_catalog.Errors()
        validate_catalog.check_rules(self.index, errors)
        validate_catalog.check_prefix_separation(self.index, errors)
        return list(errors)


class CodingStandardsCompile(_FixtureRepo):
    def compiled(self) -> dict[str, Any]:
        with (
            mock.patch.object(compile_catalog, "load_index", return_value=self.index),
            mock.patch.object(
                compile_catalog, "load_package_json", return_value={"version": "1.0.0"}
            ),
        ):
            return compile_catalog.compile_catalog()

    def test_code_rule_compiles_beside_the_fleet_rules(self) -> None:
        rules = {r["id"]: r for r in self.compiled()["rules"]}
        self.assertIn("FLT-001", rules)
        self.assertIn("CODE-001", rules)
        self.assertEqual(rules["CODE-001"]["domain"], "coding")
        self.assertEqual(rules["CODE-001"]["file"], "coding-standards/general.yaml")
        self.assertEqual(rules["CODE-001"]["check_mode"], "llm")

    def test_paths_are_carried_when_given_and_absent_otherwise(self) -> None:
        self.write(
            "coding-standards/general.yaml",
            [_rule("CODE-001", paths=["src/**/*.py", "tests/**"])],
        )
        rules = {r["id"]: r for r in self.compiled()["rules"]}
        self.assertEqual(rules["CODE-001"]["paths"], ["src/**/*.py", "tests/**"])
        self.assertNotIn("paths", rules["FLT-001"])


class CodingStandardsValidate(_FixtureRepo):
    def test_fixture_is_valid(self) -> None:
        self.assertEqual(self.problems(), [])

    def test_well_formed_paths_pass(self) -> None:
        self.write("coding-standards/general.yaml", [_rule("CODE-001", paths=["src/**"])])
        self.assertEqual(self.problems(), [])

    def test_malformed_paths_are_rejected(self) -> None:
        for bad in ([], "src/**", [""], ["src/**", "  "], [3], None):
            with self.subTest(paths=bad):
                self.write("coding-standards/general.yaml", [_rule("CODE-001", paths=bad)])
                problems = self.problems()
                self.assertTrue(
                    any("CODE-001: 'paths'" in p for p in problems), problems
                )

    def test_code_file_must_declare_its_prefix(self) -> None:
        self.index["files"] = self.index["files"][:1]
        self.assertTrue(
            any("coding-standards/general.yaml: no rule_prefix" in p for p in self.problems())
        )

    def test_fleet_prefix_inside_coding_standards_is_rejected(self) -> None:
        self.write("coding-standards/general.yaml", [_rule("FLT-002")])
        self.assertTrue(any(p.startswith("META-006: FLT-002") for p in self.problems()))

    def test_prefix_shared_with_a_fleet_file_is_rejected(self) -> None:
        self.index["files"][0]["rule_prefix"] = ["FLT", "CODE"]
        self.assertTrue(any("rule prefix 'CODE'" in p for p in self.problems()))


class RealCatalog(unittest.TestCase):
    def test_coding_standards_are_registered_with_the_code_prefix(self) -> None:
        entries = [
            e
            for e in REAL_INDEX["files"]
            if str(e.get("file", "")).startswith("coding-standards/")
        ]
        on_disk = sorted(
            catalog_sources.rel(p)
            for p in catalog_sources.CODING_STANDARDS_DIR.glob("*.yaml")
        )
        self.assertTrue(on_disk)
        self.assertEqual(sorted(e["file"] for e in entries), on_disk)
        for entry in entries:
            self.assertEqual(entry["rule_prefix"], "CODE")

    def test_loader_reads_coding_standards(self) -> None:
        files = catalog_sources.standards_files()
        self.assertIn(catalog_sources.CODING_STANDARDS_DIR / "general.yaml", files)

    def test_real_index_keeps_code_prefix_separate(self) -> None:
        errors = validate_catalog.Errors()
        validate_catalog.check_prefix_separation(REAL_INDEX, errors)
        self.assertEqual(list(errors), [])

    def test_readme_names_the_prefix(self) -> None:
        readme = (catalog_sources.CODING_STANDARDS_DIR / "README.md").read_text()
        self.assertIn("CODE-", readme)


class FleetTerms(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def hits(self, text: str) -> list[fleet_terms.Hit]:
        (self.dir / "rules.yaml").write_text(text)
        return fleet_terms.find_fleet_terms(self.dir)

    def test_real_coding_standards_have_no_fleet_terms(self) -> None:
        hits = fleet_terms.find_fleet_terms(catalog_sources.CODING_STANDARDS_DIR)
        self.assertEqual([str(h) for h in hits], [])

    def test_each_kind_of_fleet_term_fails(self) -> None:
        repo = fleet_terms.registry_names()[0]
        prefix = fleet_terms.fleet_rule_prefixes()[0]
        cases = {
            "organization": "lives under mini-app-polis on the forge",
            "organization ": "the MiniAppPolis way",
            "repository": f"as {repo} does it",
            "provider": "deploy it to Railway.",
            "provider ": "configure railway.json",
            "rule ID": f"see {prefix}-001 for why",
        }
        for kind, text in cases.items():
            with self.subTest(kind=kind):
                hits = self.hits(text)
                self.assertTrue(hits, text)
                self.assertEqual(hits[0].kind, kind.strip())

    def test_main_fails_on_a_fleet_term(self) -> None:
        (self.dir / "rules.yaml").write_text("Store secrets in Doppler.\n")
        with mock.patch("builtins.print"):
            self.assertEqual(fleet_terms.main([str(self.dir)]), 1)

    def test_main_passes_a_clean_directory(self) -> None:
        (self.dir / "rules.yaml").write_text("Name things for what they are.\n")
        with mock.patch("builtins.print"):
            self.assertEqual(fleet_terms.main([str(self.dir)]), 0)

    def test_a_file_name_is_checked_too(self) -> None:
        (self.dir / "sentry.md").write_text("clean\n")
        self.assertEqual([h.kind for h in fleet_terms.find_fleet_terms(self.dir)], ["provider"])

    def test_own_prefix_and_longer_names_do_not_count(self) -> None:
        for text in ("CODE-001 applies", "AWSOME", "awareness", "railways-are-fun-yes"):
            with self.subTest(text=text):
                self.assertEqual(self.hits(text), [])

    def test_missing_registry_fails_loudly(self) -> None:
        with self.assertRaises(FileNotFoundError):
            fleet_terms.registry_names(self.dir / "ecosystem.yaml")

    def test_empty_registry_fails_loudly(self) -> None:
        (self.dir / "ecosystem.yaml").write_text("services: []\n")
        with self.assertRaises(ValueError):
            fleet_terms.registry_names(self.dir / "ecosystem.yaml")


class ReleaseTypeCoversCodingStandards(unittest.TestCase):
    def test_rule_files_are_catalog_content(self) -> None:
        self.assertTrue(is_catalog_content("coding-standards/general.yaml"))
        self.assertTrue(is_catalog_content("standards/python.yaml"))
        self.assertTrue(is_catalog_content("index.yaml"))

    def test_the_rest_of_the_folder_is_not(self) -> None:
        self.assertFalse(is_catalog_content("coding-standards/README.md"))
        self.assertFalse(is_catalog_content("coding-standards/inbox/note.yaml"))
        self.assertFalse(is_catalog_content("README.md"))


if __name__ == "__main__":
    unittest.main()
