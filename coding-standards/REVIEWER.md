# Reviewer instructions

Generated from the rule files in this folder. Edit the rules, not this file.

Review the change against the coding standards below. For each problem, name
the rule it breaks by its ID, quote or point to the lines, and say what would
fix it. Report a rule only where the change itself breaks it, and only within
the files the rule applies to. Severity is the rule's own: ERROR must be fixed
before the change ships, WARN should be fixed, INFO is worth knowing.

## Rules

### CODE-001 — No issue-tracker, task or session references in code, docs or tests

- Severity: WARN (convention)
- Applies to: every file

Code, comments, docstrings, documentation and tests carry no issue or task IDs, links to a task board, references to a chat or working session, or private tracking notes. The codebase explains itself; the reason behind a change belongs in the code's own words, in a decision record or in the commit message.

How to check: LLM CHECK. In the added lines, flag ticket or task identifiers (for example ABC-123 style IDs used as references), links to an issue tracker or task board, and phrases such as "per our discussion", "as agreed in the session" or "see task ...". A rule ID that the codebase itself defines is not a task reference.

### CODE-002 — Refer to what a codebase does not own only through its public contract

- Severity: WARN (convention)
- Applies to: every file

A codebase may name what it depends on (a published package, a public API, a documented specification), but it does not cite another codebase's internal file paths, symbols, line numbers, resource names or relative paths into it. Those drift without notice; the public contract does not.

How to check: LLM CHECK. In the added lines, flag references into another codebase's internals: relative paths that leave the repository (../other-project/...), another project's source file paths or line numbers, its private function or class names, or its internal resource names. Naming the other project, its package, or a public endpoint or document is fine.

### CODE-003 — No hard-coded lists or counts that change over time in docs and comments

- Severity: WARN (convention)
- Applies to: every file

Documentation and comments do not state lists or counts that change as the codebase grows (how many rules, services, endpoints or items there are, or an enumerated list of them) unless the text points at the configuration file they are read from. A stated count is wrong the day something is added.

How to check: LLM CHECK. In added documentation and comments, flag a number or enumerated list describing a set that grows (rules, services, routes, files, users) when the text neither reads it from nor points to the file that holds it. Fixed facts (a protocol's three states, a version) are not counts that change.

### CODE-004 — Comments describe the code as it is, not its history

- Severity: INFO (convention)
- Applies to: every file

A code comment explains what the code does and why. History (what it replaced, what it was copied from, a dated incident) belongs in a decision record or the changelog, where it does not go stale beside the code.

How to check: LLM CHECK. In added comments and docstrings, flag history: "replaces", "used to", "previously", "copied from", "was changed because on <date>", or a narrative of an incident. A short reason why the code is the way it is is not history.

### CODE-005 — A feature has tests at every level the codebase uses

- Severity: WARN (convention)
- Applies to: every file

A new feature or behaviour change comes with tests at each level the codebase already has (unit, integration, contract, end-to-end), and uses the real sample files the project provides where the behaviour reads files.

How to check: LLM CHECK. When the change adds or changes behaviour in source code, flag it if no test in the change exercises that behaviour, or if the codebase has a test level (a tests/<level>/ directory or equivalent) that the behaviour plainly crosses and the change adds nothing there. Pure refactors, documentation and configuration-only changes are exempt.

### CODE-006 — End-to-end tests call a real external service once, on the success path

- Severity: WARN (convention)
- Applies to: `tests/**`, `**/test_*`, `**/*_test.*`, `**/*.test.*`, `**/*.spec.*`, `e2e/**`

An end-to-end run makes at most one real call to each external service, on the success path. Failure and edge paths are covered by tests that replace the service, so a run stays cheap, fast and repeatable.

How to check: LLM CHECK. In added end-to-end tests, flag more than one real call to the same external service in a run, or a real call made to exercise a failure, error or edge case that a test with the service replaced could cover.

### CODE-007 — Untrusted text reaches a shell script through an environment variable

- Severity: ERROR (convention)
- Applies to: every file

Text the author does not control (user input, issue or pull request text, task descriptions, file contents) is passed to a shell script through an environment variable and quoted there, never interpolated into the script's source by a template or string formatting. An interpolated value can run as code.

How to check: LLM CHECK. Flag added shell scripts, workflow run steps or subprocess calls that build a command or script by interpolating untrusted text (template expressions such as ${{ ... }} inside run blocks, f-strings or string concatenation passed to a shell with shell=True). Passing the value through env and referencing it as a quoted variable is the fix.

### CODE-008 — No local machine paths, account IDs or personal details in code

- Severity: WARN (convention)
- Applies to: every file

Code and documentation hold no paths from one person's machine (home directories), cloud or service account IDs, or personal details such as private email addresses. They come from configuration, so the code runs anywhere and reveals nothing about who wrote it.

How to check: LLM CHECK. In the added lines, flag absolute paths into a user's home directory (/Users/<name>/, /home/<name>/, C:\Users\<name>\), literal cloud or service account numbers, and personal email addresses or phone numbers, where configuration or an environment variable should supply them. Documented example values that are plainly placeholders are fine.

### CODE-009 — Generated files are deterministic

- Severity: WARN (convention)
- Applies to: every file

A file produced by a generator has stable ordering and no timestamps or other run-specific values, so generating it twice gives the same bytes and a check can tell when it is stale.

How to check: LLM CHECK. In added or changed code that writes a generated file, flag output that includes the current time, a random value or a run identifier, or that iterates an unordered collection without sorting it.

### CODE-010 — A skipped or refused operation is never silent

- Severity: WARN (convention)
- Applies to: every file

When code skips, drops or refuses work (a cap reached, a filter matched, an error caught and not re-raised), it reports or records that it did, with the reason, so nobody mistakes a skip for success.

How to check: LLM CHECK. In the added lines, flag a caught exception that is swallowed with no log, record or re-raise; an early return or continue that skips work for a reason the caller cannot see; and a limit or filter that drops items without counting or reporting them.

### CODE-011 — Actions in a UI are buttons or clickable cards, not standalone text links

- Severity: INFO (convention)
- Applies to: `**/*.tsx`, `**/*.jsx`, `**/*.vue`, `**/*.svelte`, `**/*.astro`, `**/*.html`

Something a user does (go to the next step, open a detail view, learn more) is offered as a real button or a clickable card. A text link standing on its own, such as "Learn more →", is not used for an action; links belong inside descriptive prose, as in a guide.

How to check: LLM CHECK. In added interface markup, flag a link that stands alone as an action (its own line or block, arrow-styled call to action, "Learn more", "View all", "Next") rather than sitting inside a sentence of prose.

### CODE-012 — A request refused for a fixable reason offers the fix in place

- Severity: INFO (convention)
- Applies to: every file

When the system refuses a request because something else has to happen first (remove the old item, replace the taken slot), it lets the user do that from where they are, with a confirmation, instead of only explaining what to do elsewhere. Both halves take part. The server's refusal carries enough structured detail for a client to offer the fix: what is in the way (its type and id), whether the caller may act on it, and which action resolves it; and that action can be taken safely, ideally in one atomic request (replace, rather than remove then add). The client confirms before acting and names exactly what will change. Example: adding an item to a slot that already holds one the caller owns is refused with the holder's id and "replace" as the action; the client asks "Replace <old item> with <new item>?" and, on yes, sends one replace request. Exceptions, which stay a plain refusal: the corrective action is not the caller's to take (the blocking item belongs to someone else), or it cannot be undone and has no confirmation step.

How to check: LLM CHECK. In added user-facing refusal paths (validation errors, conflict responses shown to a user), flag a refusal whose message tells the user to take a specific corrective action elsewhere when the same screen or response could offer that action with a confirmation. On the server side, flag such a refusal that names the corrective action only in prose, without the structured detail a client needs to offer it. Do not flag a refusal where the action is not the caller's to take, or cannot be undone and has no confirmation step.

### CODE-013 — A change stays within its stated scope

- Severity: INFO (convention)
- Applies to: every file

A change does what its description asks and no more: no extra flows for edge cases the requirement does not name, no unrelated refactors, no speculative options. A smaller change is reviewed faster and breaks less.

How to check: LLM CHECK. Compare the change with its stated objective (the pull request's description, or its task's Done when where given). Flag added code paths, options or refactors the objective does not call for. Apply only when an objective is stated.
