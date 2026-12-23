# Codebase reviews: what became of each result

One file per scope: `<repository>.md`, or `ecosystem.md` for a review of the
whole ecosystem ([ADR-0021](../docs/decisions/ADR-0021-scheduled-codebase-reviews.md)).
The working session that goes through a review's task writes what became of
each of its results here, and the next review of the same scope reads it so
the same thing is not raised twice.

**This repository is public.** Name a result by its number. Never describe a
weakness that is still open, and never quote the task.

## Format

A heading for each review, newest first, with the number its task gives it,
then a line for each result:

```markdown
# watcher-cog

## Review 12

- 1: CORE-00041
- 2: turned down, the retry is wanted (ADR-0011)
- 3: CORE-00042
```

- A result that became work gives its task's id.
- One turned down says why, since the next review raises it again only when
  that reason no longer holds. When the reason would describe an open
  weakness, say only that it was turned down and put the reason on the task.
- A review with no results still gets its heading, with `- No results.`

The heading is what marks a review as worked through: the monthly run passes
over a repository whose last review has none.
