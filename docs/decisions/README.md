# Architecture Decision Records

This directory holds the permanent record of architectural decisions
that shape the MiniAppPolis ecosystem. ADRs capture the *why* — what
forces led to a decision, what alternatives were considered, what
trade-offs were accepted. Enforceable rules derived from these
decisions live in `standards/*.yaml`.

For the process of writing or superseding an ADR, see
[`playbooks/new-adr.md`](../../playbooks/new-adr.md).

---

## Index

| ID       | Status    | Title                                                          |
|----------|-----------|----------------------------------------------------------------|
| ADR-0001 | Accepted  | [Federated Evaluation Configuration](ADR-0001-federated-evaluation-config.md) |
| ADR-0002 | Accepted  | [Type/Trait Taxonomy, Rule Applicability Scoping, and Deferred Keyword](ADR-0002-type-trait-taxonomy-and-deferral.md) |
| ADR-0003 | Accepted  | [Conformance Checker Architecture](ADR-0003-conformance-checker-architecture.md) |
| ADR-0004 | Accepted  | [`applies_to` Has a Single Meaning; `evaluator-service` Removed](ADR-0004-applies-to-single-meaning.md) |
| ADR-0005 | Accepted  | [Schema Clarity Audit — Document All Rule Fields, Formalize Traits, Specify Dispatch](ADR-0005-schema-clarity-audit.md) |
| ADR-0006 | Superseded | [Startup Registration Resilience for serve()-Based Cogs](ADR-0006-serve-startup-resilience.md) |
| ADR-0007 | Accepted  | [External Provider Failure — Reporting and Recovery Contract](ADR-0007-external-provider-failure-contract.md) |
| ADR-0008 | Accepted  | [Named Machine Keys as the Machine Identity](ADR-0008-named-machine-keys.md) |
| ADR-0009 | Accepted  | [Pipeline Cogs Run on Lambda Behind Their Own Queue](ADR-0009-pipeline-cogs-on-lambda.md) |
| ADR-0010 | Accepted  | [Infrastructure Lives in One Repository, With Its State Remote](ADR-0010-infrastructure-in-one-repository.md) |
| ADR-0011 | Accepted  | [Trigger Cogs Run on a Schedule, Not as a Resident Process](ADR-0011-trigger-cogs-on-a-schedule.md) |
| ADR-0012 | Accepted  | [Four Test Layers, Each Proving Something the Others Cannot](ADR-0012-test-layers.md) |
| ADR-0013 | Accepted  | [Railway-Hosted Cogs Are Recorded Exceptions to ADR-0009](ADR-0013-railway-cogs-as-recorded-exceptions.md) |
| ADR-0014 | Accepted  | [Review Holds Handed-Off Work Until a `Landed:` Comment Closes It](ADR-0014-board-review-handoff-and-landing.md) |
| ADR-0015 | Accepted  | [The Board Process — A Checked Review, a Complete Column, Work On Hold and Moves by Comment](ADR-0015-board-process.md) |
| ADR-0016 | Accepted  | [Each Repository Publishes the Figures It Owns](ADR-0016-repositories-publish-their-figures.md) |
| ADR-0017 | Accepted  | [The Canonical Pipeline Runs on GitHub Actions, From .github](ADR-0017-ci-cd-platform-github-actions.md) |
| ADR-0018 | Accepted  | [Task Ids Name Their Category, Numbered Per Prefix, With Children Numbered Under Their Parent](ADR-0018-task-ids-by-category.md) |
| ADR-0019 | Accepted  | [Pull Requests Are Reviewed Against Portable Coding Standards, by a Reviewer Built in .github](ADR-0019-pr-review-against-portable-coding-standards.md) |
| ADR-0020 | Accepted  | [deejay-cog Splits Into music-history-cog and music-catalog-cog, and api-deejaytools' Heavy Jobs Move to deejaytools-worker-cog](ADR-0020-deejay-cog-split-and-deejaytools-worker.md) |
| ADR-0021 | Accepted  | [The Existing Code Is Reviewed on a Schedule, Against Each System's Goal, and a Person Decides What Becomes Work](ADR-0021-scheduled-codebase-reviews.md) |
| ADR-0022 | Accepted  | [Architecture Changes Deferred or Declined, and What Would Bring Each Back](ADR-0022-deferred-architecture-changes.md) |

---

## Summaries

**ADR-0001 — Federated Evaluation Configuration.**
Per-repo `evaluator.yaml` files own type, traits, exemptions, and
deferrals. `ecosystem.yaml` becomes a registry only. Standards files
no longer carry per-repo exceptions. Unblocks scaling to arbitrary
repo count without central-file bloat.

**ADR-0002 — Type/Trait Taxonomy.**
Builds on ADR-0001. Defines seven canonical repo types
(`pipeline-cog`, `trigger-cog`, `api-service`, `shared-library`,
`static-site`, `react-app`, `standards-repo`) and composable traits
(e.g. `logger-primitive`, `cloudflare-pages`). Introduces the
`deferred` keyword for known-failing rules not yet remediated.
Reduces per-repo exception count from 62 to ~3.

**ADR-0003 — Conformance Checker Architecture.**
Conformance checking lives in `evaluator-cog`. Findings land in
`pipeline_evaluations` with a `source` field distinguishing them.
Deterministic checks for structural rules, LLM checks for soft rules,
with the split tagged in each rule's `check_notes` via the
`DETERMINISTIC CHECK.` / `LLM CHECK.` prefix (see META-005). Superseded
in part: the behavioral `pipeline_eval` flow was deleted, and
evaluation runs on demand from evaluator-cog's queue rather than on a
Prefect schedule (ADR-0009, evaluator-cog ADR-0004).

**ADR-0004 — `applies_to` Has a Single Meaning.**
`applies_to` is optional and means exactly "repo types the
conformance scanner scans for this rule." Rules that aren't repo-
source scans (EVAL-003, MONO-003, EVAL-007) omit the field;
`check_notes` is authoritative for what they read. The
`evaluator-service` pseudo-type is removed from `schema.repo_types`
— it existed only to give the field a target on rules that weren't
actually scanning a repo type.

**ADR-0005 — Schema Clarity Audit.**
Amends ADR-0002. Documents all 13 rule fields in
`schema.rule_fields` (previously only `applies_to` was documented).
Replaces prose trait-exemption language with structured `exempts:`
and `downgrades:` fields. Removes the unused `pre-rule` trait.
Reduces statuses to three (`requirement`, `convention`, `gap`);
`advisory` and `idea` removed. Adds optional `modifies:` to rules
for meta-rule interactions (MONO-001 / MONO-002). Adds a
`dispatch:` section documenting precedence across scope, trait
exemption, repo exemption, repo deferral, trait downgrade, rule
modifier, and default.

**ADR-0006 — Startup Registration Resilience.**
A transient Prefect Cloud 503 on 2026-07-22 crashed all four
`serve()`-based cogs at once and silently — the crash happened during
`serve()` deployment registration, before any flow run existed, so the
flows' `on_crashed` hooks could not fire. Because CD-015 standardizes
`serve()`-in-`main()`, the failure mode was standardized too. Adds two
independent, multiplicative layers as rules: CD-016 (in-process retry
via the shared `mini_app_polis.serve_resilience.serve_with_retry`) and
CD-017 (version-controlled Railway `ON_FAILURE` restart policy). Adds
`source="startup"` and narrowly admits `CRITICAL` as a self-report
severity for the pre-flow process lifecycle. Amends CD-015's
`check_notes` so adopting the wrapper does not read as a missing
registration pattern.

**ADR-0007 — External Provider Failure Contract.**
Generalizes ADR-0006 from Prefect-at-startup to every external provider.
Standardizes two things and deliberately declines a third. Reporting:
provider-caused failures emit `source="external_dependency"` with a
`provider=<id>` extra, so an outage is distinguishable from our own
defect — today it is not, and Pipeline Health cannot tell vendor
failure from a bug. Recovery: a service that stops because a provider
is down exits non-zero and restarts under CD-017's bounded budget.
**Degradation is explicitly out of scope** — whether a provider being
down should skip a step, fail an item, or stop the process depends on
that application's purpose, which the catalog cannot know. Adds an
`external_providers:` registry to `ecosystem.yaml` so per-provider
obligations are data rather than rule prose. Telemetry providers
(Sentry, and the finding-posting path itself) are exempt and fail
silently — a finding saying "we cannot post findings" cannot be posted.
Amended: the recovery contract now covers only the Railway API services,
since cogs recover through their queue or schedule (ADR-0009, ADR-0011,
ADR-0013), and the `external_providers:` registry was never created.

**ADR-0008 — Named Machine Keys as the Machine Identity.**
Machines authenticated with Clerk M2M opaque tokens minted from a
`CLERK_SECRET_KEY` shared across the whole fleet, so every cog resolved
to the same subject — `owner_id` could not distinguish a `deejay-cog`
write from a `transcription-cog` write — and every machine request paid
a synchronous `POST /v1/m2m_tokens/verify` to Clerk. Replaces that with
one named API key per machine, held only in Doppler as
`<MACHINE_NAME>_API_KEY` and compared in constant time against
configuration: possession of the key *is* the identity claim, so there
is no name left to self-assert. No key material reaches the database.
Humans keep Clerk session JWTs, verified locally against JWKS. The rules
both populations share move into a new `identity` library defining one
binding contract — verify, resolve, authorize, emit_audit — consumed by
each enforcement point rather than run as a central auth service.
Authority becomes roles and scopes (`<domain>.<resource>.<action>`),
with the machine roster declared in code and reconciled at boot. The
Clerk M2M path was removed outright, with no fallback. Retires CD-012
and AUTH-001; derives CD-019, AUTH-003, and AUTH-004.

**ADR-0009 — Pipeline Cogs Run on Lambda Behind Their Own Queue.**
Redefines `pipeline-cog` as a Lambda function behind an SQS queue of its
own and `trigger-cog` as a loop that starts work through the API. Retires
the eight rules that encoded Prefect on Railway (PIPE-001/004/006/009/012,
CD-005/015/016) and adds PIPE-016 to PIPE-019. Cogs not yet moved read as
backlog rather than being exempted. Supersedes ADR-0006. Amended by
ADR-0013 for the cogs that run on Railway.

**ADR-0010 — Infrastructure Lives in One Repository, With Its State Remote.**
Moves every pipeline cog's Terraform out of its repository into
mini-app-polis/infra: one root, remote state in S3, one `cog-worker`
module, secrets synced from Doppler to Parameter Store and loaded at cold
start rather than passed through Terraform. Adds the `infrastructure`
repo type and splits PIPE-016/017/018, CD-010 and CD-024 between the cog
and the infra repository, so each evaluation reads only its own. Amends
ADR-0009.

**ADR-0011 — Trigger Cogs Run on a Schedule, Not as a Resident Process.**
Redefines `trigger-cog` as a Lambda function on an EventBridge schedule,
declared in mini-app-polis/infra, after watcher-cog stopped keeping state.
Removes `trigger-cog` from CD-017, CD-024, CD-027, CD-028 and SEC-008,
whose facts either no longer exist or are checked in the infra
repository. Amends ADR-0009.

**ADR-0012 — Four Test Layers, Each Proving Something the Others Cannot.**
The catalog said which tests a pipeline cog needs but not which kinds of
test any repo must have, so a repo with only unit tests read as fully
conformant. deejaytools had unit tests and still shipped 500s that only a
real Postgres exposed, and deploy faults (wrong Clerk key, CORS, bot
protection) that only a deployed environment exposed. Defines four layers
by what each proves and runs against — unit (no I/O), integration (the
production database engine, in CI), contract (consumer-driven, against the
provider's deployed dev instance, on either side's change) and end-to-end
(a real browser on the deployed dev site, after each dev deploy) — and
derives one presence rule each, TEST-014 to TEST-017. Keeps them from
eroding with TEST-018 (every route exercised, enforced by the suite),
TEST-019 (a coverage floor that only rises), TEST-020 (tests independent
of the time of day) and API-012 (unique conflicts are 409s). Tests that
write run only against dev (CD-033); every deploy, production included,
gets a read-only smoke check (CD-032); changes reach main only through
the promotion pull request (CD-034); each commit's checks run once
(CD-035). Amends TEST-000, which scheduled end-to-end tests nightly.

**ADR-0013 — Railway-Hosted Cogs Are Recorded Exceptions to ADR-0009.**
wiki-curator-cog (a one-shot Railway process until it moves to Lambda,
decided 2026-10-14) and db-ops (three Railway crons on private
networking) stay `pipeline-cog` and exempt the queue- and Lambda-shaped
rules in their own `evaluator.yaml`, each declaring its own liveness
signal. No new repo type while db-ops is the only permanent member.
Railway cogs share `SENTRY_DSN_COGS`. Amends ADR-0009.

**ADR-0014 — Review Holds Handed-Off Work Until a `Landed:` Comment Closes It.**
Review on the task board held work handed off and work already on dev, and
a task left it only when a person completed it by hand. Now a task enters
Review with a `Handed off:` comment (what changed, repository and files,
commit message, whether committed) and is closed by a `Landed:` comment
(repository, branch, commit, CI result) from whoever confirms green CI on
dev; task-manager-cog's sweep marks it complete. A session closing out
Review checks each task against its own Done when and posts `Landed:`,
sends it back to In progress, or hands it to a cowork session. Work is
matched to tasks by Where and Done when, not ids in commits. Comments and
columns only, for Asana's free tier.
Superseded in part by ADR-0015: a `Landed:` comment no longer closes a task
on its own.

**ADR-0015 — The Board Process.**
Review holds work someone says is finished; a mechanical check (pull request
merged with green CI on `dev`, and a `Handed off:` comment answering every
Done when item) moves it to Complete, where it is marked complete, or back to
In progress with a `Rejected:` comment. One writer applies every move, each
with a named owner; sessions move tasks by `Started:` and `Handed off:`
comments. On Hold is the owner's parking column, untouched by automation.
Manual edits are polished by the next run. Grooming is renamed refining.
Detected problems go to GitHub Issues in the affected repository, not the
board.

**ADR-0016 — Each Repository Publishes the Figures It Owns.**
The repository that owns the data declares its quotable figures in
`facts.yaml`; `facts generate` writes `facts.json` (schema in
`schemas/facts.schema.json`) and `facts check` fails CI when it drifts.
Readers point at the published figure and never recount. Runtime figures
are out of scope.

**ADR-0017 — The Canonical Pipeline Runs on GitHub Actions, From .github.**
Scores GitHub Actions, GitLab CI and Dagger on Actions against the
pipeline program's goals and migration cost. The canonical pipeline is
reusable workflows in `.github`, versioned by semantic-release with a
moving major tag, with unskippable controls from organization rulesets
on the GitHub Team plan. GitLab needs Ultimate for enforced shared jobs;
Dagger adds an engine without removing the platform underneath.

**ADR-0018 — Task Ids Name Their Category.**
A new task's id is `PREFIX-NNNNN`: a category prefix from the repositories
its Where names, through a map in task-manager-cog's configuration (`UNK`
when they span categories or name none), and a five-digit number per
prefix. A compound task's children are `<parent id>-YY`. The source moves
into the template's `Source:` line and the API's per-request log; the sweep
decides person-only tasks by source. Existing ids are never renamed.

**ADR-0019 — Pull Requests Are Reviewed Against Portable Coding Standards.**
The owner's coding standards live in `coding-standards/`, with their own
README and `CODE-` prefix, free of fleet terms by a CI test, compiled into
the catalog. A reviewer built in `.github` gives agent pull requests
(against their task, then the standards) and promote pull requests every
feature of a bought reviewer — summary, inline comments, one-click
suggestions, incremental re-review, chat and fix commands, learning through
`remember:` replies — advisory only. Each review is one capped model call,
small model for promotes, the standards cached; dependency-, docs- and
generated-only promotes are skipped free; chat and commands run an agent only
when asked. Bought reviewers cost about $1 a review at roughly 340 code
promotes a month. Standards are seeded once, then grown by a monthly harvest
the owner approves rule by rule.

**ADR-0020 — deejay-cog Splits; api-deejaytools' Heavy Jobs Move to deejaytools-worker-cog.**
deejay-cog and deejaytools stay separate products, sharing overlapping logic
through common-python-utils. deejay-cog splits along its existing seam into
music-history-cog (set history, the `deejay` function) and music-catalog-cog
(the library: `deejay-library`, `deejay-intake`, `deejay-fingerprint`), each with its own repository,
pipeline, Doppler project and machine key; a new cog takes a function over by
infra pointing its deploy role at the new repository, so nothing stops or runs
twice. Anything heavy leaves api-deejaytools (song builds, Drive jobs, song
lengths, audio checks, waveforms, the deleted-event folder sweep) for
deejaytools-worker-cog on Lambda behind its own queue, which reaches the jobs only through
the API as a named machine; the in-process scheduler keeps session statuses,
queue fills and the light database-only steps. Each job type moves on its
own switch, flipped only when no event is running.

**ADR-0021 — Scheduled codebase reviews.**
A read-only job in `.github` reviews a few repositories a month, and the
ecosystem once per cycle, against the goals in `ecosystem.yaml`. Each review
files one task; a working session with the owner decides what becomes work.
Capped by budget, measured against enterprise practice, and results stay off
public logs.

**ADR-0022 — Architecture Changes Deferred or Declined.**
A change worth making only if something happens is recorded in an ADR, with
why it waits and what would bring it back, and goes on the board only when it
has a clear timeline. Deferred: an API of its own for the fleet tooling,
short-lived machine tokens, generated API clients, one entry record per event
in deejaytools, our own person ids, and one table for outside music links.
Declined: a second copy of the music library, and an owning organizer above
each deejaytools event. The ecosystem review (ADR-0021) checks whether the
reasons still hold.

---

## Status legend

- **Proposed** — drafted but not yet committed to.
- **Accepted** — the ecosystem operates on this decision.
- **Superseded** — replaced by a later ADR. The file stays in place
  with a `**Superseded by:** ADR-NNNN` line in its header; the
  superseding ADR references it in its Context section. Superseded
  ADRs are preserved — their reasoning is the audit trail for why
  the current approach exists.

Retiring rules, services, or types is different: those are deleted
outright and the git history is the record. ADRs are preserved
because the *reasoning* is the artifact, not the configuration.

See `playbooks/new-adr.md` for the supersession process.
