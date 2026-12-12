# ADR-0019: Pull Requests Are Reviewed Against Portable Coding Standards, by a Reviewer Built in .github

**Date:** 2026-12-12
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
free; if paid, about $0.50 a review and $10 a month.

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

---

## Decision

**The owner's coding standards live in a portable subdirectory of this
repository, compiled into the catalog. A reviewer built in `.github` on
`anthropics/claude-code-action` reviews agent pull requests and promote pull
requests against them, advisory only, inside a per-review and monthly cap.
Standards are seeded once from the fleet's code and the owner's working
history, then grown by a harvest the owner approves rule by rule.**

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
- Recurring points are grouped into candidate rules, phrased without fleet
  terms, each linking the comments it came from. One paid model call per
  batch, dry-run first.
- Candidates arrive as one pull request through the new-standard playbook.
  Nothing becomes a rule without the owner's merge. Rejected candidates are
  recorded so they are not proposed again.
- The instruction file a reviewer reads is generated from the subdirectory,
  so a merged rule reaches the next review.

### 4. The reviewer

- **Built, not bought.** A reusable review workflow in `.github`, run from the
  shared pipeline's pull request runs, on `anthropics/claude-code-action`
  with its own prompt, with the API key and spend limit of a workspace of its
  own. No new infrastructure beyond GitHub Actions and the existing API.
- **Which pull requests:** agent pull requests (drafts into `dev`) and
  promote pull requests (`dev` to `main`). No pull requests are added for
  direct pushes to `dev`. Others are not reviewed.
- **Agent pull requests** are reviewed first against their task (Done when
  and Constraints: is the objective met), then against the standards. The
  agent's pull request carries its task's Done when and Constraints in its
  body so the reviewer and the owner read the same objective. The board's
  post-merge Review check stays as it is and is not duplicated.
- **Promote pull requests** are reviewed against the standards on their diff.
  A promote whose changes are only generated files (lockfiles, `facts.json`,
  release files) is skipped by a free, deterministic filter before any model
  call.
- **Advisory only.** The reviewer comments and blocks nothing. Agent pull
  requests stay drafts the owner merges. Promote pull requests are never held
  by it.

### 5. Budget

- At most about $0.50 a review and $10 a month, held in Doppler, never in
  code. Each run's cost (the action's `total_cost_usd`) is recorded through
  the API, as agent runs are, and the monthly total is read before a run
  starts.
- Agent pull requests come first: a review of one is not skipped while
  promote reviews could be. A smaller model reviews promote diffs.
- A review past the monthly cap is skipped and logged (a comment on the pull
  request and a record), never silently dropped.

---

## Consequences

**Positive:**
- The owner's criteria are written once, portably, and applied by both the
  pull request reviewer and evaluator-cog.
- Agent pull requests are checked against their own task before the owner
  reads them — the precondition for letting the agent take larger tasks.
- Cost per review is known and capped by the fleet, and the review prompt is
  ours, so it can check a task's objective, which no bought tool reads.

**Negative / trade-offs:**
- At about 500 promote pull requests a month, $10 does not review them all,
  even at cents each; once the cap is reached, the rest of the month's
  promotes are skipped and logged. Coverage of promotes is partial until the
  owner raises the cap.
- A built reviewer is code to maintain: its prompt, its filter, its spend
  records.
- Without a vendor's learning store, improvement comes only through the
  harvest the owner approves — slower, by design.

---

## Alternatives Considered

**CodeRabbit or Greptile.** Their own review quality and learning are
strong, but both now charge about $1 a review; at this volume that is fifty
times the budget. Neither reads a task's Done when, and their learning store
would compete with the subdirectory as the record.

**Greptile's free Starter for agent pull requests only.** Covers agent
volume at no cost, but adds a second reviewer, cannot review promotes, and
still cannot check the task's objective unless the body carries it — which
the built reviewer gets anyway.

**GitHub Copilot code review.** Needs a Copilot seat before any review, and
its per-review model and cost are not disclosed, so the cap cannot be set in
advance.

**Anthropic's managed Claude Code Review.** Reported at $15 to $25 a review.

**Standards in their own repository.** Rejected by the owner for a
subdirectory with a no-fleet-terms test: one place to edit, still portable by
copying the folder.

**Blocking merges on the review.** Deferred: once the reviewer has proven
itself, an agent pull request that passes review to standard may stop being a
draft and auto-merge into `dev`. Not this decision.

---

## Plan

Filed as subtasks of the decision's task, one repository each, in order.

1. **Add the portable coding-standards subdirectory and its no-fleet-terms
   test.** Done when: `coding-standards/` exists with a README stating its
   purpose and the `CODE-` rule-ID prefix; its rules compile into the catalog
   beside the fleet's; a deterministic test in CI fails when a fleet term
   (repository names from the registry, the organization name, the fleet's
   providers, fleet rule-ID prefixes) appears inside it, with a test for the
   failing case. Where: ecosystem-standards. Effort: M. Executor: cowork.
   Blocked by siblings: none.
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
4. **Record review runs and their monthly spend.** Done when: the API stores
   one record per review (repository, pull request, kind agent or promote,
   cost, outcome reviewed or skipped and why) and answers the month's spend,
   for the reviewer's machine principal, with tests at every level. Where:
   api-kaianolevine-com. Effort: M. Executor: cowork. Blocked by siblings:
   none.
5. **Carry the task's Done when and Constraints in agent pull requests.**
   Done when: the agent workflow writes the task's Done when and Constraints
   into each pull request's body under fixed headings. Where: .github.
   Effort: S. Executor: agent. Blocked by siblings: none.
6. **Provide the reviewer's secrets and caps.** Done when: the reviewer's
   Anthropic key (its own workspace with a spend limit), its API key, and
   the per-review and monthly caps sync from Doppler to GitHub organization
   secrets and variables, and the key is in rotator-cog's inventory. Where:
   infra. Effort: S. Executor: cowork. Blocked by siblings: none.
7. **Review agent and promote pull requests against the standards.** Done
   when: a reusable review workflow, run from the shared pipeline's pull
   request runs, reviews agent pull requests against their task then the
   standards, and promote pull requests against the standards; skips
   generated-only promotes with no model call; reads and records spend
   through the API, puts agent reviews first, and skips past the cap with a
   comment and a record; comments only, blocking nothing. Where: .github.
   Effort: M. Executor: cowork. Blocked by siblings: 3, 4, 5, 6.
8. **Check the coding standards in the whole-repository LLM pass.** Done
   when: evaluator-cog's LLM pass reads the `CODE-` rules from the compiled
   catalog and reports findings against them, with tests. Where:
   evaluator-cog. Effort: S. Executor: agent. Blocked by siblings: 1.
9. **Harvest review threads and session corrections into candidate rules.**
   Done when: a monthly workflow reads the organization's pull request review
   threads and the subdirectory's inbox of session corrections, groups
   recurring points with one paid call per batch (dry-run first, cost
   recorded), skips recorded rejections, and opens one pull request of
   candidates through the new-standard playbook. Where: .github. Effort: M.
   Executor: cowork. Blocked by siblings: 2, 4, 7.
