# ADR-0021: The Existing Code Is Reviewed on a Schedule, Against Each System's Goal, and a Person Decides What Becomes Work

**Date:** 2026-12-23
**Status:** Accepted
**Repo:** ecosystem-standards
**Depends on:** ADR-0015 (the board process), ADR-0019 (the pull request
reviewer)

---

## Context

The pull request reviewer (ADR-0019) sees only what a promote changes. A
problem already in the code, or merged before findings had to be answered,
is never looked at again. evaluator-cog's LLM pass runs only when asked
for, sees a small sample of a repository, and judges catalog rules only.
Nothing looks at whether a repository does what it is for, or how the
repositories fit together.

Until now there was also nothing to judge that against. `ecosystem.yaml` said
what each service does and how it is built, not what it is for. Each active
service, and the ecosystem as a whole, now has a `goal` and a `working_when`,
written with the owner.

The owner's measure is that every piece of software solves a clearly defined
goal, and that anything which would meet the goal better is worth
considering. The ecosystem is built to the standard of enterprise software,
within a limited budget.

---

## Decision

**A scheduled, read-only job in `.github` reviews one scope at a time, a
repository or the whole ecosystem, against its goal. Each review files one
board task holding everything it found. A working session goes through that
task with the owner, files a task for each result he accepts, and closes the
original.**

### 1. Two reviews, one job

- **Repository review.** One repository, its code, tests, configuration and
  documents.
- **Ecosystem review.** The fleet as a whole, worked from the goals, the
  contracts between services, the shared libraries' use, the workflows, the
  infrastructure, the ADRs and the repository reviews since the last one. It
  opens code where those point to something and does not reread the fleet.

They are the same job with a different scope and instructions. There is no
new service.

### 2. What a repository review looks for

Each against the repository's goal and the ecosystem's:

1. **Functionality.** Does it do what its goal says, for the people it is
   for? What is missing, half-finished or awkward to use, and what
   `working_when` says that the code does not make true.
2. **Wrong or silent failures.** Code that gives a wrong result, or fails
   without anyone hearing about it.
3. **Security.** Access that is too open, exposed secrets, unchecked input.
4. **Weak tests.** Tests that would still pass if what they cover broke.
5. **Unneeded code.** Dead, duplicated or needlessly complex code, and code
   that serves no part of the goal.
6. **Documents that no longer match.** Comments and READMEs describing
   something the code does not do.
7. **Industry practice and improvements.** How this kind of software is well
   built today, and what would make this one better at its goal.

Style and formatting are the pull request reviewer's, and catalog rules are
evaluator-cog's; neither is repeated here. The review reads code, not usage:
where a goal turns on people using something, it says it cannot tell.

### 3. How industry practice is used

- The bar is enterprise practice. Being small is not a reason to fall short
  of it; cost can be.
- Practice is looked up when the review runs, and cited, not taken from the
  model's memory.
- A practice is a reason to look, not a result by itself. An improvement says
  how it serves the goal, what it costs to run, and any cheaper way to most
  of the benefit.
- Where an ADR departs from a practice on purpose, the review checks only
  whether the reason still holds.

### 4. What the ecosystem review looks for

- For each system: is its goal still wanted, is it being met, and would
  something else meet it better? Something else includes a bought or free
  service, another part of the ecosystem, a simpler version, or nothing.
  Switching has a cost, and keeping what is there is a valid answer.
- Across them: goals that overlap, goals nothing serves, what is built twice,
  boundaries that no longer make sense, failures nobody would notice, and
  decisions the code no longer follows.

It reads as an architect's review: a short assessment of where the ecosystem
stands and what should be kept, then a few suggestions in order of value,
each with its evidence, its trade-off, a rough size and what happens if
nothing is done. It is guidance, not a list of defects. A review may question
a goal and never rewrites one: goals are the owner's.

### 5. When

- **Repositories:** once a month, a set number of active repositories, the
  one reviewed longest ago first. Open review tasks do not reduce the number;
  the budget is what limits a month.
- A repository whose own last review has not been worked through yet is
  passed over, since a second look would mostly repeat it.
- **Ecosystem:** once at the end of each cycle, when every active repository
  has been reviewed since the last ecosystem review. Then the cycle starts
  again.

### 6. Cost

- One cap per review and one for the month, both apart from the pull request
  reviewer's, so neither can use up the other's. The ecosystem review counts
  against the same two.
- A review starts only when the rest of the month's budget covers a whole
  one. A repository the budget did not reach goes first the next month.
- The caps, the number of repositories a month, the limits on results and the
  model are configuration, synced from Doppler, never code. The owner's first
  values are 10 USD a review, 30 USD a month and four repositories, to be set
  again from real costs.
- Every run records its cost through the API, as the pull request reviewer's
  do.

### 7. What reaches the owner

- **The most important results, not the first ones.** The review covers its
  whole scope, ranks what it found, and only then cuts to the limits. The
  first limits are 10 findings, for what is wrong or missing, and 3
  improvements, for what could be better, listed apart. An ecosystem review
  has only suggestions.
- **Checked first.** A second look, with a fresh context, tests each result
  against the code and drops what does not hold up or needs nothing done.
- **Not blind to the rest of the fleet.** Both looks can read `infra` and
  `common-python-utils`, so what is scheduled or handled there is not
  reported as missing. Only the repository under review gets results.
- **Nothing hidden.** The task says how many results were left out, and which
  parts of the scope the budget did not reach, so a short list never reads as
  a clean one.
- Each finding has its place in the code, why it matters and a suggested fix.
  One that asks for no change is left out.

### 8. From results to work

- A review files one task through `POST /v1/tasks`, for a working session
  (executor cowork). It files nothing an agent would pick up, opens no pull
  request and no Issue, and changes no code.
- The session goes through the results with the owner. Each one accepted is
  filed as its own task; from an ecosystem review it may instead become an
  ADR, a changed goal, a coding standard or a catalog rule. The original is
  then closed.
- This is on purpose slower than the pull request reviewer, which fixes at
  once inside the pull request. A promote's findings are about the change in
  hand; these are about whether something is worth doing at all.

### 9. Not raising the same thing twice

- The API keeps each review's results, numbered.
- The session records what became of each number in `codebase-reviews/` in
  this repository, one file per scope: the task it became, or that it was
  turned down and why. That entry is also what marks the review as worked
  through.
- The next review of the same scope reads both. It does not raise again what
  was turned down, unless what the reason rested on has changed, or what
  already has a task.

### 10. What stays private

The workflow's logs and this repository are public. Results, security
findings above all, go only to the board task and the API. The job prints
counts and costs, uploads no artifact, and `codebase-reviews/` names a result
by its number and never describes an open weakness.

---

## Consequences

**Positive**

- Code nobody is changing gets looked at, and against what it is for.
- The owner sees a short, ranked list per repository and decides what becomes
  work, so a review cannot fill the board.
- Goals are read regularly, so one that is out of date gets noticed.

**Negative / trade-offs**

- A full cycle takes months. A problem in a repository just reviewed waits
  for the next cycle unless a promote touches it.
- Each review costs the owner a working session, not only the model's price.
- The largest repositories may not be covered whole within the cap. The task
  says what was missed, and the cap can be raised.
- A model's reading of functionality is a judgement. The second look and the
  session are there because some of it will be wrong.

---

## Alternatives Considered

**Extend evaluator-cog's LLM pass.** It already runs over whole
repositories, but on a small sample of each and against catalog rules, and its
results are findings on a dashboard, not something to discuss. Reviewing
against a goal needs a run that can look around.

**One model call per repository, as the pull request reviewer does.** Cheap
and predictable, but the larger repositories do not fit in one call.

**File each finding as its own task, or fix it at once.** Faster, but it puts
work on the board, or in the code, that nobody decided was worth doing.

**Review every repository each month.** More than the budget, and more than
the owner could work through.

**Stop reviewing while review tasks are open.** Keeps the list short, but
declined by the owner: the limit is budget, not how many are open.

**Judge improvements by the ecosystem's size.** Would excuse most gaps, since
one person runs it. Declined by the owner: it is meant to be built as
enterprise software, with cost as the limit.

---

## Plan

The repository review first. Each step is a task of its own.

1. **Record codebase reviews in the API.** Done when: the reviewer machine
   can record a codebase review (scope, commit, cost, numbered results), read
   the last review of each scope and the month's spend on them alone, and
   file a board task as a source of its own, with tests at every level.
   Where: common-python-utils, api-kaianolevine-com.
2. **Provide the settings.** Done when: the two caps, the number of
   repositories, the result limits and the model sync from Doppler. Where:
   infra.
3. **Review one repository on request.** Done when: a run by hand, a dry-run
   with its estimate unless told otherwise, reviews the repository named,
   checks its results, files its task, records its cost and prints no result
   to the log. CD-006 allows this workflow's request. Where: .github,
   ecosystem-standards.
4. **Try it on one repository.** Done when: one paid run has gone the whole
   way, its session held and its outcomes recorded, and its real cost, with
   an estimate for a month and for an ecosystem review, is written below.
   Where: .github, ecosystem-standards.
5. **Run it monthly.** Done when: the schedule picks repositories as section
   5 says and stops at the budget. Where: .github.
6. **Review the ecosystem at the end of a cycle.** Done when: the same job
   takes the ecosystem as its scope and runs once every repository has been
   reviewed. Where: .github.

### The trial

music-history-cog, 2026-12-23, review 690.

- **Cost.** 0.97 USD, against an estimate of 1.32, in under four minutes. The
  dry run's estimates for every active repository come to about 52 USD, 2.15
  on average, the largest 8.29. So a month of seven is about 15 USD at the
  average, and no repository is expected to reach the cap of 10. An ecosystem
  review is estimated at 4.45, for the documents and configuration it starts
  from; the cap holds it to 10.
- **Results.** 10 findings and 1 improvement. The session accepted 10, one of
  them in part, and turned down 1; they became seven tasks. One the owner
  widened, since the fix suggested would have missed a partial failure, and
  one described a fault that was live on four playlists.
- **What was wrong with them.** One and a half rested on code in another
  repository the review could not see. One had another result's text. Two
  said themselves that they were minor or planned. Each is changed in
  the job: both looks read `infra` and `common-python-utils`, a verdict must
  name the result it is about, and one that asks for no change is dropped.
- **What went wrong around it.** The task could not be filed, because the API
  running then did not know its source, and a re-run began to pay for the
  same review again before it was cancelled. The job now asks the API first,
  never reviews on a re-run, and can file a recorded review by itself.
- **Not known.** How much of the repository was opened: the run that failed to
  file did not keep it. The next review's task says so.
- **The values from here:** 10 USD a review and 30 a month, as before, and
  up to seven repositories a month instead of four, which takes a cycle from
  six months to about three and a half. The budget still ends a month that costs more.
