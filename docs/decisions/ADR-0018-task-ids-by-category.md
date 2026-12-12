# ADR-0018: Task Ids Name Their Category, Numbered Per Prefix, With Children Numbered Under Their Parent

**Date:** 2026-12-12
**Status:** Accepted
**Repo:** ecosystem-standards
**Depends on:** ADR-0015

---

## Context

Every task on the board carries its id as a prefix on its name
(`<id> · <title>`), because the board runs on Asana's free tier and has no
custom fields. task-manager-cog is the only writer and the only minter. Until
now the prefix said where a task came from, not what it is for:

- `MINI-` for tasks filed by hand and for any task refining found without an
  id; `VN-` for voice notes; `ROT-` for secret rotations; `INF-` for the
  infra apply job's person-only steps; `DEEJ-` on some older deejaytools
  work. `MINI` ended up as a catch-all: most of the board is `MINI-####`.
- Each prefix counts up from 1 with no padding, so ids sort badly and give
  no sense of scale.
- Splitting a compound task mints unrelated numbers for its children
  (`MINI-1108` and `MINI-1109` under `MINI-1103`), so a child's id says
  nothing about its parent.
- The sweep decides which tasks are person-only (never refined or
  dispatched) by prefix: `ROT` and `INF`. That only works while the prefix
  means the source.

The owner wants a task's id to say at a glance what area it is for. Once the
source leaves the id, where a task came from still has to be answerable.

---

## Decision

**A new task's id is `PREFIX-NNNNN`: a category prefix taken from the
repositories its Where names, through a map in task-manager-cog's
configuration, and a five-digit number from that prefix's own sequence. A
child of a compound task is `<parent id>-YY`. The source moves into the
task's template and the API keeps a record of every task request. Existing
ids are never renamed.**

### The id

- **Top-level:** `PREFIX-NNNNN`. The prefix is uppercase letters (any
  length, not fixed at three). The number is the highest top-level number
  in use for that prefix, legacy unpadded ids included, plus one, written
  with five digits (`MINI-1132` in use → the next `MINI` id is `MINI-01133`).
- **Child:** `<parent id>-YY`, two digits, the next free number under that
  parent, carrying the parent's prefix and number whatever the child's own
  repository. It applies to any parent, a legacy one included
  (`VN-3-01`), so a split never mints an unrelated number.
- An id never changes after it is minted. task-manager-cog stays the only
  minter.

### The category

- The repository-to-category map is configuration in task-manager-cog
  (`categories.yaml`), not code and not this catalog. Adding a repository or
  a category is a change to that file. This ADR does not list the
  categories; the map is the record.
- A task whose Where names repositories of one category takes that
  category. A task whose repositories span categories, that names no mapped
  repository, or that has no Where takes the map's fallback, `UNK`.
- Two sources keep a prefix of their own, outside the map: secret rotations
  (`ROT`) and the infra apply job's person-only steps, which take the infra
  category's prefix. No other source has a prefix; voice notes are no longer
  `VN`.

### The source

- The board's template gains a `Source:` line, written by task-manager-cog
  when it creates the task (manual, voicenote, discord, github-issue,
  secret-rotation, infra-apply). Refining never changes it.
- **Person-only by source, not prefix.** The sweep leaves a task alone when
  its Source is secret-rotation or infra-apply, and, for older tasks with no
  Source line, when its prefix is `ROT` or `INF`. An infra-repository task
  filed by hand is refined and dispatched like any other.
- api-kaianolevine-com stores one record per task request: source,
  external_id, calling principal, arrival time, the draft exactly as sent,
  and the id minted for it once the task exists. The owner can read it by
  task id or external_id. Kept with the task, no expiry.

### Legacy ids

`MINI-####`, `VN-#`, `INF-#`, `ROT-#` and `DEEJ-#` stay as they are on every
task, comment, commit and `Blocked by` line. Everything that mints, parses or
links ids accepts both forms; the shared contract in common-python-utils
holds the one id pattern consumers read.

---

## Consequences

**Positive:**
- An id says what area a task is for, and a child's id names its parent.
- The sweep's person-only decision no longer depends on what a prefix
  happens to mean, so infra code work can take the infra prefix and still be
  refined and dispatched.
- Where a task came from stays answerable from its template and the API's
  request log after the source leaves the id.
- New categories and repositories are a configuration edit.

**Negative / trade-offs:**
- A shared repository reads by where the code is, not what it is for: wiki
  pages built in a website repository take the website category, and
  task-contract types in the shared library take the shared library's.
  Accepted.
- A task filed with no Where is minted `UNK` and keeps it after refining
  fills its Where, because ids never change.
- Two id shapes live side by side indefinitely, so every parser carries
  both.
- DOC-016's deny list still names only `MINI-`; widening it to the new
  shape would flag the id parsers' own tests, so it is left for a
  separate rule change.

---

## Alternatives Considered

**Hand-picked categories, or an override line on the task.** Rejected: a
judgement call at filing time, and an override line is one more field to get
wrong. The map settles it mechanically.

**Renaming existing tasks to the new form.** Rejected: ids appear in
comments, commit messages and `Blocked by` lines across the fleet; renaming
breaks every reference for no gain.

**Keeping the source in the id (`VN-`, `DC-` for Discord) beside a
category.** Rejected: two meanings in one prefix is what made `MINI` a
catch-all. The source is one field of the task, and the API's request log
keeps the full record.

**Fixed three-letter prefixes.** Rejected: `NOTES`, `INFRA` and `COMMON`
read better than abbreviations, and nothing parses by length.
