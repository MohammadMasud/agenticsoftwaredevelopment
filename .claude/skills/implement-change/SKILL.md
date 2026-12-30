---
name: implement-change
description: Implement an agreed feature or defect fix in the project's codebase, with the smallest correct change, following its conventions, and with tests. Use once acceptance criteria (and a design, if the change needs one) are settled.
---

# Implement a change

Make the smallest change that meets the acceptance criteria, in the style of the codebase, and leave evidence that it works.

## Before you write code

1. **Confirm the inputs:** acceptance criteria, the design or plan if there is one, and the paths you're allowed to change. If criteria are missing or contradictory, stop and ask.
2. **Read the conventions:** `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, lint and format config, and two or three neighbouring files that do something similar. Match their patterns for naming, errors, logging, tests and structure.
3. **Find the real entry point** (route, handler, job, command) and trace the path to where the change belongs. List the callers of anything shared you'll modify.
4. **Establish a baseline:** run the relevant existing tests (or the project's check command) before changing anything, so you know which failures are yours.
5. **For a defect: reproduce it first,** ideally as a failing test. A fix without a reproduction is a guess.

## While implementing

- **Smallest diff:** no unrelated refactors, renames or formatting changes. Note improvements you saw for later instead.
- **Reuse** existing helpers and abstractions before adding new ones.
- **Compatibility:** don't change public signatures, payloads, defaults or error formats unless the criteria require it; if you must, keep the old shape working or flag it as breaking.
- **Errors:** handle failures at the boundary that owns them. Never swallow an error silently; log with enough context to diagnose, and no secrets or personal data.
- **Multi-step writes:** consider what happens if step 2 of 3 fails or the request is retried: use transactions, idempotency keys or compensating steps as the codebase does.
- **Data changes:** migrations are reversible where possible, safe on existing rows, and separate from code that depends on them when the project deploys them separately.
- **Security:** validate input, check authorization on every new path, parameterize queries, never hardcode secrets.
- **Tests alongside the code:** use the `developer-testing` skill. A new behaviour gets a test; a fixed defect gets a regression test that fails without the fix.
- **Stay in scope:** only edit assigned paths. If the change needs files outside them, ask the coordinator.

## Before handing off

- [ ] The project's build, lint, type check and relevant tests pass (state the commands you ran).
- [ ] Each acceptance criterion is covered by a test or a described manual check.
- [ ] New tests fail without the change (checked at least for the defect's regression test).
- [ ] No debug output, commented-out code, TODOs without a ticket, or stray files.
- [ ] No secrets, credentials or personal data added to code, logs or fixtures.
- [ ] Docs, changelog, config examples and migrations updated if the project expects them.
- [ ] The diff contains only what the change needs.

## Hand off

```
Change: <summary in one or two sentences>
Files: <paths changed, grouped by purpose>
Behaviour: <what users or callers will notice; breaking changes called out>
Checks run: <command → result, one per line>
Not verified: <behaviour still needing independent testing, environments not tried>
Follow-ups: <improvements noticed but not made>
```
