# ADR-0020: deejay-cog Splits Into music-history-cog and music-catalog-cog, and api-deejaytools' Heavy Jobs Move to deejaytools-worker-cog

**Date:** 2026-12-14
**Status:** Accepted
**Repo:** ecosystem-standards
**Depends on:** ADR-0008 (named machine keys), ADR-0009 (pipeline cogs on
Lambda), ADR-0010 (infrastructure in one repository), ADR-0012 (test layers)

---

## Context

**deejay-cog does two jobs from one repository.** It processes the owner's
DJ sets (the CSV drop zone, VirtualDJ live history, Spotify playlists, the
repair pass, the local summary tools) and it manages the owner's music
library (new-music intake, retagging, the library jobs and reconcile,
fingerprinting, the music safety checks and rollback, FX). It runs four
Lambda functions, each behind a FIFO queue of its own and declared in
mini-app-polis/infra: `deejay` (the shared worker), `deejay-library`,
`deejay-intake` and `deejay-fingerprint`. Every change to the repository
runs the whole suite and redeploys all four, so set-history work (TIDAL,
SwingStation) re-releases the functions that write the owner's music files.

The two sides already meet only through api-kaianolevine-com and its
database. Inside the repository they share three small modules
(`api_client`, `_pipeline_eval`, `_shared_deadline`) and one import that
crosses the line: the library's `music_tags` builds its catalog lookup with
set history's `ingest_to_api.build_ingest_tracks`, so a file is looked up
under the same key a played track is recorded under. One mode sits on the
wrong function: `retag-music` is library work, but the API routes it to the
shared `deejay` queue (only `library-*` modes go to `deejay-library` and
`new-music` to `deejay-intake`).

**deejay-cog and deejaytools overlap.** Both tag audio in many formats,
both match song titles and artists (Music Reporting reuses deejay-cog's
matching), and both work in Google Drive. Converging them, with deejaytools
as the home of all music tooling, was considered and declined: deejay-cog is
the owner's own pipeline and deejaytools is a multi-user event platform.

**api-deejaytools is the one service doing pipeline work in-process.** A
scheduler loop in each API worker (`services/scheduler.py`) runs a pass
every 30 seconds: session statuses and queue fills for running floor
trials, feedback email retries, the change feed, unfinished event
purchases, song builds, a batch of the Postgres-backed Drive job queue,
song lengths, one audio check (FFmpeg), the waveform backfill and, hourly,
the sweep of deleted events' folders. The heavy steps share the API
container's memory and the pass itself with the event-time steps: the
folder sweep carries a per-pass limit because a backlog once held the pass,
and the queue fills with it, for minutes. The deejaytools database is
reachable only over Railway's private network, and api-deejaytools has no
machine callers or machine identity (its ADR-0008).

---

## Decision

**deejay-cog and deejaytools stay separate products. deejay-cog splits along
its existing seam into music-history-cog (set history) and
music-catalog-cog (the library). Anything heavy leaves api-deejaytools for
deejaytools-worker-cog, on Lambda behind its own queue; its in-process scheduler keeps the event-time work and the light
steps.**

### 1. Separate products, shared code

- deejay-cog's successors are the owner's own pipeline; deejaytools is the
  event platform. No feature moves between them.
- Logic both need (multi-format tagging, the title/artist matching Music
  Reporting reuses, Drive handling) lives in common-python-utils and is
  imported by both. It is never copied from one into the other.
- The owner's catalog, library and set history stay in
  api-kaianolevine-com's database. deejaytools' data stays in its own.

### 2. The split

| Cog | Modes | Functions it deploys |
|-----|-------|----------------------|
| music-history-cog | `process-new-files`, `ingest-live-history` (with Spotify sync, the repair pass, and the local summary and collection tools) | `deejay` |
| music-catalog-cog | `retag-music`, `new-music`, `library-backfill`, `library-reconcile` (with every library step, fingerprinting, music safety and rollback, FX, owner edits, and the library's operator commands) | `deejay-library`, `deejay-intake`, `deejay-fingerprint` |

- Each cog has its own repository, pipeline, tests, Doppler project and
  named machine key (ADR-0008). They meet only through api-kaianolevine-com
  and its database.
- The shared plumbing goes to common-python-utils where it is not already
  there: the shared-deadline check, the run-report shim's conveniences (the
  repository name becomes a parameter), and the catalog lookup key that
  `build_ingest_tracks` computes, as one function both cogs call. Each cog
  keeps a thin `api_client` naming its own machine key.
- deejay-cog's ADRs go with the side they govern; ADR-0006 (Lambda behind
  SQS) applies to both.

### 3. Taking a flow over without a gap or an overlap

- The functions and queues stay where they are, with their names. What
  changes is which repository deploys each one: infra points each function's
  deploy role at the new repository, and the new repository's first deploy
  replaces the code on the same function. Until that deploy, deejay-cog's
  code keeps running there, so nothing stops and nothing runs twice.
- `retag-music` moves to the library queue first, while still inside
  deejay-cog: the library worker learns to accept it, then the API routes it
  there. After that, each function runs one side's modes only.
- watcher-cog, the API's mode names and the dispatch endpoint do not
  change. Renaming functions or queues is not part of this decision.
- deejay-cog is archived once both cogs have taken over all four functions.

### 4. deejaytools-worker-cog

- Anything heavy leaves the API. The heavy jobs (song builds, Drive jobs,
  song lengths, audio checks, the waveform backfill and the deleted-event
  folder sweep) run on a Lambda function behind an SQS FIFO queue of its own,
  declared in infra like every other cog (ADR-0010). api-deejaytools
  enqueues a job when it creates one, as api-kaianolevine-com dispatches
  for its cogs, instead of leaving it for the next pass.
- The in-process scheduler keeps the work that must react within seconds
  during an event (session statuses and queue fills) and the light steps
  that only touch the database (feedback email retries, the change feed,
  unfinished event purchases).
- A song build's upload bytes stay staged in Postgres (api-deejaytools
  ADR-0001); the worker fetches them through the API for the build it has
  claimed, and the API keeps the lease, the filename reservation and the
  retries.
- The worker is its own repository and reaches the jobs only through
  api-deejaytools, as a named machine (ADR-0008): it claims a job through an
  internal route, does the Drive and FFmpeg work, and posts the result back.
  Claims, leases and retries stay in the API, next to the data, and the
  deejaytools database stays on Railway's private network. api-deejaytools
  gains its first machine caller, so CD-030 stops being exempt there.

### 5. Running events are never disrupted

- Each job type moves on its own switch. The scheduler keeps running a job
  type until the worker has run it in production; the switch is flipped
  only when no event is running, and flipping it back is the rollback.
- music-history-cog's work waits for TIDAL and SwingStation, which are
  built on deejay-cog as it is today; they move with the rest of set
  history.

---

## Consequences

**Positive**

- A set-history change no longer redeploys or re-tests the functions that
  write the owner's music files, and the reverse.
- api-deejaytools' container stops carrying song builds, FFmpeg decodes
  and Drive backlogs, so a slow Drive step can no longer hold up queue fills during
  an event.
- api-deejaytools stops being the exception to ADR-0009 for its heavy work.

**Negative / trade-offs**

- Two more repositories to keep conformant, each with its own pipeline,
  Doppler project and machine key.
- Code shared through common-python-utils is released before either cog can
  use it, so a shared change is two steps.
- api-deejaytools gains a queue to keep in step with its database, and the
  event-time steps still run in-process.

---

## Alternatives Considered

**deejaytools as the home of all music tooling.** One platform for the
owner's library and for events. Declined by the owner: deejay-cog is
personal, deejaytools is for many users, and features would have to migrate
one by one if the owner's tooling ever opened up.

**Keep deejay-cog whole, with path-filtered pipelines.** Cheaper, but one
suite and one release still cover all four functions, which is what the
split exists to end.

**A second Lambda built from api-deejaytools' own repository.** The least
code moved, as deejay-cog deploys four functions from one repository. Declined:
Lambda cannot reach the database on Railway's private network, and opening a
public proxy to it is a worse trade than a handful of internal routes. A
worker repository with direct database access was declined for the same
reason.

**Move all of api-deejaytools' scheduler to Lambda.** A pass every few
seconds during an event is not a queue job, and the queue fills must react
within seconds; they stay in-process.
