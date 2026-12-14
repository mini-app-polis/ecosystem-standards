# Coding standards

The things I look for when I review code, and the styles I prefer, written
down so they hold across codebases.

They are portable on purpose. Nothing in this folder names a particular
codebase, organization, hosting provider or toolchain built around them, so
the folder can be copied into another codebase or company as it is and used
as a starting point, even where the targets there differ.

## Rule IDs

Every rule here has an ID of the form `CODE-NNN`. IDs are never reused: a
retired rule's ID stays retired.

## Rule files

Each `*.yaml` file at the top of this folder holds a `standards:` list. A
rule carries:

| Field | Required | What it is |
|---|---|---|
| `id` | yes | `CODE-NNN` |
| `title` | yes | One line naming the rule |
| `status` | yes | `requirement`, `convention` or `gap` |
| `dimension` | yes | The kind of concern the rule addresses |
| `severity` | yes | `ERROR`, `WARN` or `INFO` if the rule is broken |
| `description` | yes | What the rule asks for, and why |
| `checkable` | yes | Whether a reviewer checks it automatically |
| `check_notes` | when checkable | How it is checked; opens with `DETERMINISTIC CHECK.` or `LLM CHECK.` |
| `paths` | no | The files the rule applies to, as globs (`src/**/*.py`, `tests/**`); absent means every file |

A rule with `paths` applies only to files matching at least one of them, so
review rules can differ by path.

## Reviewer instructions

`REVIEWER.md` in this folder is the instruction file a code reviewer reads:
every rule here, written out as instructions. It is generated from the rule
files and never edited by hand; a change to a rule regenerates it.

## Inbox and rejections

- `inbox/` holds notes that are not rules yet, one Markdown file each.
- `rejected.md` lists candidates that were not accepted, one bullet each
  (title, then the reason), so they are not proposed again.

## How rules are added

A rule is added only with my approval. Candidates come from reviewing
existing code, from corrections I have made in working sessions, and from
recurring points in code review; each arrives as a proposed change I merge,
edit or reject.
