#!/usr/bin/env python3
"""Generate the reviewer instruction file from the portable coding standards.

``coding-standards/REVIEWER.md`` is what a pull request reviewer reads: every
rule in ``coding-standards/``, written out as instructions. It is generated,
never edited by hand, so a merged rule reaches the next review (ADR-0019).
The compiler carries the same text in the catalog, so a whole-repository
pass reads the same instructions as the pull request reviewer.

The output is deterministic: rules in ID order, no timestamps. It lives
inside the portable folder and so names nothing outside it.

Exit codes: 0 written or fresh, 1 ``--check`` found the file stale or
missing, 2 the rules would not load.

Usage:
    python3 scripts/generate_reviewer_instructions.py [--check] [--out PATH]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import catalog_sources
from catalog_sources import iter_rules

#: The instruction file's name inside coding-standards/.
FILENAME = "REVIEWER.md"

_HEADER = """\
# Reviewer instructions

Generated from the rule files in this folder. Edit the rules, not this file.

Review the change against the coding standards below. For each problem, name
the rule it breaks by its ID, quote or point to the lines, and say what would
fix it. Report a rule only where the change itself breaks it, and only within
the files the rule applies to. Severity is the rule's own: ERROR must be fixed
before the change ships, WARN should be fixed, INFO is worth knowing.
"""


def coding_rules() -> list[dict[str, Any]]:
    """Every rule in coding-standards/, in ID order."""
    folder = catalog_sources.CODING_STANDARDS_DIR
    rules = [rule for path, rule in iter_rules() if path.parent == folder]
    return sorted(rules, key=lambda rule: str(rule.get("id") or ""))


def _text(value: Any) -> str:
    return " ".join(str(value or "").split())


def render(rules: list[dict[str, Any]]) -> str:
    """The instruction file for these rules."""
    lines = [_HEADER, "## Rules", ""]
    if not rules:
        lines += ["No rules yet.", ""]
    for rule in rules:
        paths = rule.get("paths")
        scope = (
            ", ".join(f"`{p}`" for p in paths)
            if isinstance(paths, list) and paths
            else "every file"
        )
        lines += [
            f"### {rule.get('id')} — {_text(rule.get('title'))}",
            "",
            f"- Severity: {rule.get('severity')} ({rule.get('status')})",
            f"- Applies to: {scope}",
            "",
            _text(rule.get("description")),
            "",
        ]
        if rule.get("check_notes"):
            lines += [f"How to check: {_text(rule.get('check_notes'))}", ""]
    return "\n".join(lines).rstrip("\n") + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 when the file differs from what would be generated",
    )
    parser.add_argument(
        "--out",
        default=None,
        help=f"Where the file is (default: coding-standards/{FILENAME})",
    )
    args = parser.parse_args(argv)
    out = Path(args.out) if args.out else catalog_sources.CODING_STANDARDS_DIR / FILENAME

    try:
        text = render(coding_rules())
    except Exception as exc:  # noqa: BLE001 — unreadable rules are fatal
        print(f"FATAL: could not load the coding standards: {exc}", file=sys.stderr)
        return 2

    if args.check:
        current = out.read_text() if out.exists() else None
        if current != text:
            print(
                f"FAIL - {out.name} is stale: run "
                f"scripts/generate_reviewer_instructions.py and commit the result.",
                file=sys.stderr,
            )
            return 1
        print(f"OK - {out.name} is up to date.")
        return 0

    out.write_text(text)
    print(f"OK - wrote {out.name}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
