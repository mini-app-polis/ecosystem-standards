#!/usr/bin/env python3
"""Keep fleet terms out of the portable coding standards (ADR-0019).

``coding-standards/`` holds the owner's own standards, written so the folder
can be copied into another codebase on its own. Nothing inside it may name
the fleet: its repositories, its organization, the providers it runs on, or
the rule IDs of the fleet's catalog. This finds any that do.

The terms come from their sources of truth, so there is no second list to
keep in step:

  repository names   every service ``id`` (and ``repo``, where given) in the
                     registry, ecosystem.yaml
  organization       ``ORGANIZATION`` below, matched with or without its
                     hyphens
  providers          ``PROVIDERS`` below — the one place they are listed
  rule-ID prefixes   every ``rule_prefix`` index.yaml declares for a file
                     outside coding-standards/, matched as ``PREFIX-NNN``

The registry is slated for removal. When it goes, this raises rather than
quietly checking fewer terms: point ``registry_names`` at whatever replaces
it.

Matching is case-insensitive and whole-token: a term counts only where it is
not part of a longer name (letters, digits, ``_`` or ``-`` around it). A
``.`` does not join names, so ``railway.json`` and a sentence ending in a
provider's name both count. File names are checked too.
Rule-ID prefixes are matched case-sensitively, followed by ``-`` and a digit
or ``GAP-``. Deterministic: no network, no model call.

Exit codes: 0 clean, 1 fleet terms found, 2 a source would not load.

Usage:
    python3 scripts/fleet_terms.py [DIRECTORY]
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import catalog_sources
from catalog_sources import load_yaml

#: The GitHub organization the fleet lives in.
ORGANIZATION = "mini-app-polis"

#: The providers the fleet runs on, by the names they are written as. The
#: one place they are listed. A general tool a standard may reasonably name
#: anywhere (git, GitHub, Python) is not a fleet provider.
PROVIDERS: tuple[str, ...] = (
    "Railway",
    "Doppler",
    "Sentry",
    "Cloudflare",
    "AWS",
    "Asana",
    "Clerk",
    "Healthchecks",
    "Discord",
)

#: Characters that continue a name. A term bordered by one of these is part
#: of a longer name and does not count.
_NAME_CHARS = r"A-Za-z0-9_\-"


@dataclass(frozen=True)
class Hit:
    """One fleet term found in one file."""

    path: Path
    line: int
    term: str
    kind: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.kind} '{self.term}'"


def registry_names(ecosystem_path: Path | None = None) -> list[str]:
    """Every repository name in the registry.

    Raises ``FileNotFoundError`` when the registry is gone, and
    ``ValueError`` when it lists no services: either way the check would
    otherwise run with no repository names and pass on anything.
    """
    path = ecosystem_path or catalog_sources.ECOSYSTEM_PATH
    if not path.exists():
        raise FileNotFoundError(
            f"{path.name} is gone: fleet_terms.registry_names reads repository "
            f"names from it. Point it at the registry that replaced it."
        )
    services = load_yaml(path).get("services") or []
    names: set[str] = set()
    for service in services:
        if not isinstance(service, dict):
            continue
        for key in ("id", "repo"):
            if service.get(key):
                names.add(str(service[key]))
    if not names:
        raise ValueError(f"{path.name} lists no services: no repository names to check")
    return sorted(names)


def fleet_rule_prefixes(index: dict[str, Any] | None = None) -> list[str]:
    """Rule prefixes index.yaml declares for files outside coding-standards/."""
    index = index if index is not None else catalog_sources.load_index()
    inside = catalog_sources.rel(catalog_sources.CODING_STANDARDS_DIR) + "/"
    prefixes: set[str] = set()
    for entry in index.get("files") or []:
        if not isinstance(entry, dict) or not entry.get("file"):
            continue
        if str(entry["file"]).startswith(inside):
            continue
        prefix = entry.get("rule_prefix")
        if prefix is None:
            continue
        prefixes.update(prefix if isinstance(prefix, list) else [prefix])
    return sorted(str(p) for p in prefixes)


def _term_pattern(term: str) -> re.Pattern[str]:
    return re.compile(
        rf"(?<![{_NAME_CHARS}]){re.escape(term)}(?![{_NAME_CHARS}])",
        re.IGNORECASE,
    )


def _organization_pattern() -> re.Pattern[str]:
    # mini-app-polis, MiniAppPolis, miniapppolis, mini_app_polis
    joined = r"[-_ ]?".join(re.escape(part) for part in ORGANIZATION.split("-"))
    return re.compile(joined, re.IGNORECASE)


def _prefix_pattern(prefixes: list[str]) -> re.Pattern[str] | None:
    if not prefixes:
        return None
    alternatives = "|".join(re.escape(p) for p in prefixes)
    return re.compile(rf"(?<![A-Za-z0-9_])({alternatives})-(?:GAP-)?\d")


def patterns(
    index: dict[str, Any] | None = None, ecosystem_path: Path | None = None
) -> list[tuple[str, re.Pattern[str]]]:
    """``(kind, pattern)`` for every fleet term, from the sources of truth."""
    out: list[tuple[str, re.Pattern[str]]] = [("organization", _organization_pattern())]
    out += [("repository", _term_pattern(n)) for n in registry_names(ecosystem_path)]
    out += [("provider", _term_pattern(p)) for p in PROVIDERS]
    prefix = _prefix_pattern(fleet_rule_prefixes(index))
    if prefix is not None:
        out.append(("rule ID", prefix))
    return out


def find_fleet_terms(
    directory: Path,
    index: dict[str, Any] | None = None,
    ecosystem_path: Path | None = None,
) -> list[Hit]:
    """Every fleet term in every file under ``directory``, file names included."""
    compiled = patterns(index, ecosystem_path)
    hits: list[Hit] = []
    for path in sorted(p for p in directory.rglob("*") if p.is_file()):
        relative = path.relative_to(directory)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = ""
        lines = [relative.as_posix()] + text.splitlines()
        for number, line in enumerate(lines):
            for kind, pattern in compiled:
                for match in pattern.finditer(line):
                    hits.append(Hit(relative, number, match.group(0), kind))
    return hits


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    directory = Path(args[0]) if args else catalog_sources.CODING_STANDARDS_DIR
    try:
        hits = find_fleet_terms(directory)
    except (OSError, ValueError) as exc:
        print(f"FATAL: {exc}")
        return 2
    if hits:
        print(f"FAIL - {len(hits)} fleet term(s) in {directory.name}/:")
        for hit in hits:
            print(f"  - {hit}")
        print(
            "\n  The portable coding standards name no fleet repository, "
            "organization, provider or rule ID (ADR-0019)."
        )
        return 1
    print(f"OK - no fleet terms in {directory.name}/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
