# ADR-0019: Pull Requests Are Reviewed Against Portable Coding Standards, by a Reviewer Built in .github

**Date:** 2026-12-12 (revised 2026-12-14: the reviewer matches a bought
reviewer's features, at the lowest cost per review; revised 2026-12-23: every
finding is answered in the review run, and an open one holds the promote)
**Status:** Accepted
**Repo:** ecosystem-standards
**Depends on:** ADR-0012, ADR-0015, ADR-0017

---

## Context

Code review is the last step of the development process with nothing
behind it.

- evaluator-cog reviews whole repositories against the compiled catalog,
  but only after a release, and the catalog's rules cover how repositories
  run (pipeline, layout, operations) far more than how code is written.
- Agent pull requests are drafts into `dev` that the owner reads and merges
  by hand. The board's Review check (ADR-0015) compares a task's comments
  against its Done when after merge; nothing reads the code before it.
- Promote pull requests (`dev` to `main`) are merged on green checks with no
  review.

What the owner cares about most is not the reviewer but the criteria: the
things he looks for and the styles he prefers, written down so they hold
across codebases, and portable, so they are a starting point he can take to
another codebase or company even where the targets there differ. The
reviewer is the tool that applies them.

Volume, counted on GitHub for 2026-11-12 to 2026-12-12: 520 promote pull
requests opened across the organization (509 merged), 13 agent pull
requests, 22 Dependabot pull requests into `dev`. The budget is cheap or
free. The first version capped it at about $0.50 a review and $10 a month;
the revision sets the caps from a dry-run (section 6).

Current prices, checked 2026-12-12:

| Option | How it is billed | At this volume |
|---|---|---|
| CodeRabbit | Seats were replaced on 2026-12-08 by $1 credits: 1 credit a review on Essentials, 3 on Advanced ([PricingSaaS](https://pricingsaas.com/news/article/coderabbit-replaced-seat-pricing-with-carrot-credits)) | about $530 a month |
| Greptile | $30 a developer a month with 50 reviews, then $1 a review; Plus and Apex reviews cost 3 and 10 credits; a free Starter plan gives one developer 50 credits a month ([Greptile v4](https://www.greptile.com/blog/greptile-v4), [UsagePricing](https://www.usagepricing.com/blueprint/greptile)) | about $530 a month; Starter covers agent PRs only |
| GitHub Copilot code review | Billed in AI credits at undisclosed per-review model cost, plus GitHub Actions minutes; Copilot Business is $19 a user a month including $19 of credits ([GitHub changelog](https://github.blog/changelog/2026/04/27/github-copilot-is-moving-to-usage-based-billing/), [GitHub docs](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)) | over $19 a month before any review; cost per review not knowable in advance |
| Anthropic Claude Code Review (managed) | Usage credits, multi-agent with verification; reported at $15 to $25 a review ([Claude Code docs](https://code.claude.com/docs/en/code-review-costs), [Codacy](https://blog.codacy.com/ai-code-review-cost-per-pull-request-what-engineering-teams-actually-pay-in-2026)) | far over budget |
| `anthropics/claude-code-action` in our own workflow | API tokens at list price plus Actions minutes; the run reports its own `total_cost_usd`; a small diff review is cents ([Claude Code GitHub Actions](https://docs.claude.com/en/docs/claude-code/github-actions)) | cents a review; capped by us |

CodeRabbit, Greptile and Copilot all read repository instruction files
(AGENTS.md, CLAUDE.md, copilot-instructions.md); CodeRabbit and Greptile
also learn from pull request feedback into their own stores.

What a bought reviewer gives, beyond the review itself: a summary and
file-by-file walkthrough of each pull request; inline comments with
severity; suggested fixes applied in one click; re-review of only what a
new push changed; chat in the pull request, with commands to fix a finding,
write docstrings or tests, or resolve a merge conflict; preferences learned
from the developer's replies; review rules by path and a strictness
setting; linter and security-scanner results folded into the review; and
dashboards of review activity. The owner wants every one of these, built
from what the fleet already has, as cheaply as possible.

Recount for 2026-11-13 to 2026-12-13, from each repository's `main`
history: 475 promote pull requests carried changes; 133 of them carried only
dependency updates (common-python-utils, identity, Dependabot) or
documentation; 342 carried code. Of those, 284 carried a single change.

---

## Decision

**The owner's coding standards live in a portable subdirectory of this
repository, compiled into the catalog. A reviewer built in `.github` gives
every feature of a bought reviewer to promote pull requests, and every
finding is fixed, accepted with a reason or left to the owner before the
promote merges: each review is one model call, with the cheapest
model that fits the pull request and the standards as a cached prefix; chat
commands run an agent only when the owner asks, and one more capped run
answers the findings of a review that has any. Standards are seeded
once from the fleet's code and the owner's working history, then grown by a
harvest the owner approves rule by rule.**

### 1. Portable standards

- A subdirectory of ecosystem-standards (`coding-standards/`) with its own
  README and its own rule-ID prefix (`CODE-`), so its rules read as the
  owner's standards, not the fleet's.
- Nothing inside it names fleet tooling, repositories, the pipeline, the
  board or fleet rule IDs. A deterministic test in this repository's CI fails
  when a fleet term (the registry's repository names, the organization's
  name, the fleet's providers and its rule-ID prefixes) appears inside it.
- The catalog compiles it in beside the fleet rules, so the pull request
  reviewer and evaluator-cog's whole-repository LLM pass check the same
  rules. Nothing inside points back out. It can be taken elsewhere by copying
  the folder or with `git subtree split`.
- A rule may name the paths it applies to (globs), so review rules can
  differ by path.
- The subdirectory is the one record. A reviewer's own learned preferences
  are at most a cache.

### 2. Seeding

The first standards are drafted from a review of the fleet's existing code
and of the owner's working-session history (the corrections and preferences
he has given), as candidates he approves, edits or rejects in one pull
request.

### 3. Growth: harvest and approve

- A scheduled harvest (monthly) reads pull request review threads on GitHub
  (the reviewer's comments, the owner's replies and own comments, resolved
  threads, applied and dismissed suggestions) and the corrections working
  sessions record as candidate notes in the subdirectory's inbox.
- A reply that starts with `remember:` on any reviewed pull request is a
  candidate the harvest always carries, in the owner's words. Nothing is
  written when the reply is made, so it costs nothing.
- Recurring points are grouped into candidate rules, phrased without fleet
  terms, each linking the comments it came from. One paid model call per
  batch, dry-run first.
- Candidates arrive as one pull request through the new-standard playbook.
  Nothing becomes a rule without the owner's merge. Rejected candidates are
  recorded so they are not proposed again.
- The instruction file a reviewer reads is generated from the subdirectory,
  so a merged rule reaches the next review.

### 4. The review

- **Built, not bought.** A reusable review workflow in `.github`, run from the
  shared pipeline's pull request runs. A short script calls the model API
  directly: one call per review, returning structured findings, not an
  agent loop. No new infrastructure beyond GitHub Actions and the existing
  API.
- **Which pull requests:** promote pull requests (`dev` to `main`), the one
  gate for all work, an agent's and a working session's alike. Others are
  not reviewed.
- **Free filters first.** A deterministic filter skips, with no model call, a
  promote whose changes are only dependency updates, documentation or
  generated files (lockfiles, `facts.json`, release files), and posts a
  one-line note saying so.
- **What a review posts**, as one GitHub review:
  - a summary and a file-by-file walkthrough;
  - every finding as a review thread, with a severity and the rule it rests
    on: on the changed lines, or on the file when it is about lines outside
    the change. One on a file the promote does not change is a thread on a
    changed file, naming its real place. A finding that asks for no change
    and no decision is not posted;
  - a GitHub suggestion block wherever the fix is a small edit, so it is
    applied in one click;
  - the pull request's failing checks (linters, security scanning, tests),
    read from GitHub, listed in the summary rather than re-run.
- **Incremental.** A new push to a reviewed pull request is reviewed only
  from the last commit already reviewed, recorded through the API.
- **Context.** The model reads the diff, the changed files in full and a map
  of the repository's files, under a size cap. Anything wider is
  evaluator-cog's whole-repository pass.
- **Strictness** is set per repository (which severities are posted), in the
  repository's own configuration.
- **Every finding gets an outcome.** After a review with findings, of any
  severity, a capped agent run in the same job gives each one: FIXED, a
  pull request into `dev` whose thread the next review resolves when it sees
  the fix; ACCEPTED, for WARN and INFO only, the reason posted as a reply and
  the thread resolved; or NEEDS OWNER, a question, the thread left open. An
  ERROR is never accepted by the run. On a head that is itself a review fix,
  findings are accepted or left open and never fixed again.
- **An open thread holds the promote.** `main` requires conversations
  resolved, and requires the review of the promote's current head to be over,
  so a promote cannot merge ahead of its findings. A finding with no outcome
  (a cap reached, a failed run) stays open. A review that was skipped or
  failed holds nothing, so an outage never blocks a merge. All of this stays
  in the pull request: no board task and no GitHub Issue. This replaces the
  first version's advisory-only review, and the later one where only an ERROR
  held: WARN and INFO findings listed in the review body were not acted on.

### 5. Chat and commands

- A pull request comment that mentions the reviewer runs
  `anthropics/claude-code-action` on that pull request: questions about the
  change, and commands to fix a finding, add docstrings or tests, or resolve
  a merge conflict, committed to the pull request's branch.
- Only the owner's comments trigger it, and only on agent and promote pull
  requests. It runs only when asked, so it costs nothing otherwise, and each
  run has its own cap.

### 6. Cost

- **Model by job:** a small model reviews promote pull requests; the stronger
  one runs to answer a review's findings and for chat and commands.
- **Prompt caching:** the generated standards and the repository map are a
  cached prefix, so each review pays mostly for its own diff.
- **Caps:** a cap per review, per command run and per month, held in Doppler,
  never in code, set from a dry-run over a sample of the last month's pull
  requests before the first paid review. Each run's cost is recorded
  through the API, as agent runs are, and the monthly total is read before a
  run starts.
- Agent pull requests come first: a review of one is not skipped while
  promote reviews could be.
- A review past the monthly cap is skipped and logged (a comment on the pull
  request and a record), never silently dropped.
- Expected at the recounted volume: cents per promote review and a few cents
  to tens of cents per agent review, about $10 to $20 a month before chat and
  commands. The dry-run confirms it.

### 7. Dashboards

Review records (repository, pull request, kind, cost, outcome, findings by
severity) are kept by the API and shown beside the fleet's other pipeline
data; no separate dashboard service.

---

## Consequences

**Positive:**
- Every feature of a bought reviewer, at a cost the fleet sets and records.
- The owner's criteria are written once, portably, and applied by both the
  pull request reviewer and evaluator-cog.
- Agent pull requests are checked against their own task before the owner
  reads them — the precondition for letting the agent take larger tasks. No
  bought reviewer reads a task's Done when.
- What the reviewer learns lands in the owner's standards, through his
  merge, not in a vendor's store.

**Negative / trade-offs:**
- A built reviewer is code to maintain: its prompt, its filter, its comment
  formatting, its spend records.
- One call over the diff and the changed files sees less than a reviewer
  that indexes the whole codebase; subtle bugs across files are more often
  missed. evaluator-cog's whole-repository pass covers the standards, not
  every such bug.
- Chat and commands cost an agent run each; the cap limits them.
- Without a vendor's learning store, improvement comes only through the
  harvest the owner approves — slower, by design.

---

## Alternatives Considered

**CodeRabbit or Greptile.** Their own review quality and learning are
strong, but both now charge about $1 a review; at this volume that is
several times the cost of building the same features. Neither reads a
task's Done when, and their learning store would compete with the
subdirectory as the record.

**Greptile's free Starter for agent pull requests only.** Covers agent
volume at no cost, but adds a second reviewer, cannot review promotes, and
still cannot check the task's objective unless the body carries it — which
the built reviewer gets anyway.

**GitHub Copilot code review.** Needs a Copilot seat before any review, and
its per-review model and cost are not disclosed, so the cap cannot be set in
advance.

**Anthropic's managed Claude Code Review.** Reported at $15 to $25 a review.

**Every review as an agent run (`claude-code-action` for reviews too).** An
agent loop reads more and costs more per review than one structured call;
kept for chat and commands, where the owner asks for it.

**Reviewing promotes only after release, in evaluator-cog.** Cheaper still,
but findings would arrive after merge, and the pipeline's evaluation is
deterministic; one cheap call per promote reviews before merge.

**Standards in their own repository.** Rejected by the owner for a
subdirectory with a no-fleet-terms test: one place to edit, still portable by
copying the folder.

**Only ERROR findings hold the promote.** How it ran from 2026-12-18 to
2026-12-23. Nearly every finding was a WARN or an INFO, so it was listed in the
review body and nothing asked for an answer.

---

## Plan

Filed as subtasks of the decision's task, one repository each, in order.

1. **Add the portable coding-standards subdirectory and its no-fleet-terms
   test.** Done when: `coding-standards/` exists with a README stating its
   purpose and the `CODE-` rule-ID prefix; its rules compile into the catalog
   beside the fleet's; a rule may name the paths it applies to; a
   deterministic test in CI fails when a fleet term (repository names from
   the registry, the organization name, the fleet's providers, fleet rule-ID
   prefixes) appears inside it, with a test for the failing case. Where:
   ecosystem-standards. Effort: M. Executor: cowork. Blocked by siblings:
   none.
2. **Seed the first coding standards for approval.** Done when: one pull
   request to `coding-standards/` proposes candidate rules drafted from a
   review of the fleet's code and the owner's working-session corrections,
   each with its evidence, and the owner has merged, edited or rejected each;
   rejections are recorded. Where: ecosystem-standards. Effort: M. Executor:
   cowork. Blocked by siblings: 1.
3. **Generate the reviewer instruction file from the standards.** Done when:
   a command generates the instruction file from `coding-standards/`, CI
   fails when the committed file is stale, and the catalog build includes it.
   Where: ecosystem-standards. Effort: S. Executor: agent. Blocked by
   siblings: 1.
4. **Record review runs, their spend and the last commit reviewed.** Done
   when: the API stores one record per review or command run (repository,
   pull request, kind agent, promote or command, cost, outcome reviewed or
   skipped and why, findings by severity, the last commit reviewed) and
   answers the month's spend and a pull request's last reviewed commit, for
   the reviewer's machine principal, with tests at every level. Where:
   api-kaianolevine-com. Effort: M. Executor: cowork. Blocked by siblings:
   none.
5. **Carry the task's Done when and Constraints in agent pull requests.**
   Done when: the agent workflow writes the task's Done when and Constraints
   into each pull request's body under fixed headings. Where: .github.
   Effort: S. Executor: agent. Blocked by siblings: none.
6. **Provide the reviewer's secrets and caps.** Done when: the reviewer's
   Anthropic key (its own workspace with a spend limit), its API key, and
   the per-review, per-command and monthly caps sync from Doppler to GitHub
   organization secrets and variables, and the key is in rotator-cog's
   inventory. Where: infra. Effort: S. Executor: cowork. Blocked by
   siblings: none.
7. **Review agent and promote pull requests.** Done when: a reusable review
   workflow, run from the shared pipeline's pull request runs, skips
   dependency-, documentation- and generated-only promotes with no model
   call; otherwise makes one model call (small model for promotes, the
   stronger one for agent pull requests, the standards as a cached prefix)
   and posts one GitHub review with a summary and walkthrough, inline
   comments with severity and rule, suggestion blocks and the failing
   checks; reviews agent pull requests against their task then the
   standards; reviews a new push only from the last reviewed commit; reads
   and records spend through the API, puts agent reviews first, and skips
   past the cap with a comment and a record; blocks nothing. A dry-run over
   a sample of the last month's pull requests reports the expected cost
   before the caps are set. Where: .github. Effort: M. Executor: cowork.
   Blocked by siblings: 3, 4, 5, 6.
8. **Check the coding standards in the whole-repository LLM pass.** Done
   when: evaluator-cog's LLM pass reads the `CODE-` rules from the compiled
   catalog and reports findings against them, with tests. Where:
   evaluator-cog. Effort: S. Executor: agent. Blocked by siblings: 1.
9. **Harvest review threads and session corrections into candidate rules.**
   Done when: a monthly workflow reads the organization's pull request review
   threads, `remember:` replies and the subdirectory's inbox of session
   corrections, groups recurring points with one paid call per batch
   (dry-run first, cost recorded), skips recorded rejections, and opens one
   pull request of candidates through the new-standard playbook. Where:
   .github. Effort: M. Executor: cowork. Blocked by siblings: 2, 4, 7.
10. **Answer chat and commands in reviewed pull requests.** Done when: a
    comment by the owner that mentions the reviewer on an agent or promote
    pull request runs `anthropics/claude-code-action` to answer, or to fix
    a finding, add docstrings or tests, or resolve a merge conflict on the
    pull request's branch; each run is capped and recorded through the API;
    comments by anyone else do nothing. Where: .github. Effort: M.
    Executor: cowork. Blocked by siblings: 4, 6, 7.
