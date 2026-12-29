# ADR-0022: Architecture Changes Deferred or Declined, and What Would Bring Each Back

**Date:** 2026-12-29
**Status:** Accepted
**Repo:** ecosystem-standards
**Depends on:** ADR-0015 (the board process), ADR-0021 (the scheduled
reviews, which read the ADRs)

---

## Context

A review of the whole ecosystem in December 2026 asked how it would be built
from scratch, to enterprise practice with cost as the main limit, and what
to move toward today. Most of what it found became board tasks. Some of it
is right for where the ecosystem may go and not for how it is used now, and
some the owner turned down.

Those had nowhere good to live. ADR-0015's Blocked column is for tasks
waiting on other tasks or a date. A task waiting on something that may never
happen goes stale there, and closing it without a record loses the reasoning,
so the same idea is worked out again from nothing.

---

## Decision

**A change worth making only if something happens is recorded in an ADR, with
the reason it waits and what would bring it back. It goes on the board only
when it has a clear timeline.** The changes below are deferred or declined on
those terms.

### Deferred

#### The fleet tooling gets its own API and database

- **The change.** The board, releases, signals and secret rotation move out
  of api-kaianolevine-com to an API with its own database.
- **Why it is worth having.** Today they share one process and one database
  with the sites, booking and lessons, so a fault on either side stops the
  other. It is the largest isolation gain the review found.
- **Why not now.** It adds another API and database to the monthly bill, and
  the owner is not raising that for now.
- **Bring it back when** the owner is ready to add the cost, and the domains
  inside api-kaianolevine-com have been separated in the code. Work out a
  firm price first: the review had only a guess, of 3 to 6 USD a month.

#### Machines prove themselves with short-lived tokens

- **The change.** Callers in AWS and GitHub Actions present tokens their
  platform signs, which expire in minutes, instead of a stored key. Callers
  on Railway keep a key, since Railway signs none.
- **Why it is worth having.** A leaked key works until it is rotated.
- **Why not now.** ADR-0008 accepted that trade knowingly, and rotator-cog
  now replaces machine keys on a schedule. Moving every caller is a large
  job for what is left to gain. ADR-0008's objections to Clerk's short-lived
  tokens, a vendor call on every request and one shared subject, do not
  apply to these.
- **Bring it back when** a machine key leaks, or rotating them becomes a
  burden. It would amend ADR-0008.

#### API clients are generated from the API's description

- **The change.** deejaytools-com's types and the Python client's models are
  generated from each API's published OpenAPI document.
- **Why it is worth having.** Types kept by hand can drift from the API.
- **Why not now.** deejaytools-com ADR-0002 decided that the web app owns its
  view of the contract and checks every response against it. The Python
  models are already shared with api-kaianolevine-com through
  common-python-utils. A smaller change is planned instead: checking what the
  web app needs against the live API before each release.
- **Bring it back when** a mismatch still reaches production with that check
  in place. It would supersede deejaytools-com ADR-0002.

#### One record for an entry at an event

- **The change.** In api-deejaytools, a registration, its song, its check-in
  and its run all point to one entry record.
- **Why it is worth having.** Nothing ties them together today. A
  registration is matched to a song by comparing names.
- **Why not now.** The entries the match misses can be linked by hand, and
  nothing shows yet that this is a burden.
- **Bring it back when** event staff regularly have to link songs to
  registrations by hand.

#### People have an id of our own

- **The change.** Rows in both databases point to our own person id, and
  Clerk's user id becomes one way to sign in.
- **Why it is worth having.** Clerk's id says who owns a row today, so
  changing sign-in provider would cut people off from their own data.
- **Why not now.** It costs nothing while Clerk stays.
- **Bring it back when** the owner plans to change sign-in provider, or to
  open the music tools to other people. Do it before either.

#### One table for links to outside music services

- **The change.** A set's links to outside services are rows in one table.
- **Why it is worth having.** Spotify, TIDAL and SwingStation are each stored
  differently, so every new service needs new columns or tables.
- **Why not now.** The services in use already work.
- **Bring it back when** the owner decides to add another service. Do it
  first, so the new service is the first to use it.

### Declined

#### A second copy of the music library

The library's audio lives in Google Drive, and the databases hold only its
details. The owner does not want a second copy, and accepts that losing the
Drive folder would lose the files.

#### An owning organizer above each deejaytools event

The review proposed it so that organizers the owner does not know could not
reach each other's events. They already cannot: anyone can buy an event and
becomes its event manager (api-deejaytools ADR-0017), and a staff role works
only on the event it was granted for (api-deejaytools ADR-0012). What was
left was splitting the shared FX pool by organizer, and api-deejaytools
ADR-0017 accepts the pool as shared.

**Reconsider if** the owner decides the FX pool should not be shared.

### Keeping this current

- The ecosystem review (ADR-0021) reads the ADRs, and checks whether each
  reason here still holds and whether anything that would bring a change back
  has happened.
- A change that comes back gets its own ADR where it shapes later work. That
  ADR amends this one, and the board gets its tasks.
- A change deferred later is recorded in an ADR in the repository it belongs
  to, or here in ecosystem-standards when it crosses repositories.

---

## Consequences

**Positive**

- The board holds only work that can go ahead, or that waits on other tasks
  or a date.
- The reasoning is kept where decisions are looked for, so an idea that comes
  up again starts from what was already worked out.

**Negative / trade-offs**

- Nothing watches for these conditions between ecosystem reviews. A leaked
  key or a new streaming service has to remind someone to look here.
- The ecosystem accepts the risks each deferral describes until then.

---

## Alternatives Considered

**Leave them on the board, in Blocked with a condition.** The board supports
it, and nothing would act on them by mistake. But most would sit there
indefinitely, among work that is really waiting its turn.

**Park them in On Hold.** That column is for tasks the owner sets aside on
purpose. It keeps the task and not the reasoning.

**Keep them only in the review document.** It has the full detail, but it is
outside the repositories, where nobody looks for a decision.

**BACKLOG.md in this repository.** It is a list of open items for
ecosystem-standards itself, ticked off as they are done. These need their
reasoning kept, and may never be done.

**An ADR in each repository.** Closer to the code, but most of these cross
repositories, and the set is easier to find and to reread in one place.
