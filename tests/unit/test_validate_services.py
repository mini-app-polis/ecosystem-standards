"""Tests for validate_catalog.check_services: every active service has a goal."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_catalog  # noqa: E402

DOD = {"definitions_of_done": {"new_cog": {}}}
WHOLE = {"goal": "g", "working_when": "w"}


def problems(ecosystem: dict) -> list[str]:
    errors = validate_catalog.Errors()
    validate_catalog.check_services(ecosystem, DOD, errors)
    return [str(e) for e in errors]


def test_an_active_service_without_a_goal_is_reported() -> None:
    service = {"id": "a", "status": "active", "dod_type": "new_cog", "goal": " "}
    found = problems({**WHOLE, "services": [service]})
    assert found == [
        "a: missing or empty 'goal'",
        "a: missing or empty 'working_when'",
    ]


def test_an_archived_service_needs_none() -> None:
    assert problems({**WHOLE, "services": [{"id": "a", "status": "archived"}]}) == []


def test_the_ecosystem_needs_its_own() -> None:
    assert problems({"services": []}) == [
        "ecosystem.yaml: missing or empty top-level 'goal'",
        "ecosystem.yaml: missing or empty top-level 'working_when'",
    ]


def test_the_registry_passes() -> None:
    registry = yaml.safe_load((ROOT / "ecosystem.yaml").read_text())
    dod = yaml.safe_load((ROOT / "definitions-of-done.yaml").read_text())
    errors = validate_catalog.Errors()
    validate_catalog.check_services(registry, dod, errors)
    assert not errors
