---
name: developer-testing
description: Write and run the tests a developer owns for a change before handing it off - unit and integration tests for new behaviour, a regression test for a fixed defect, and the project's checks. Not the independent verification done by the testing role (see regression-testing).
---

# Test a change during development

Prove that the change does what the acceptance criteria say, at the cheapest level that can prove it, and that you didn't break its neighbours.

## Choose the level

| What you need to prove | Test level |
|---|---|
| logic, calculations, validation, branching | unit test |
| the change works with the real database, queue, file system or framework wiring | integration test |
| a user-visible flow across the stack | one end-to-end test for the main path, only if the project has the setup |
| an API contract with another team or service | contract test (or a schema check) |

Prefer many small fast tests over a few slow broad ones. Use the project's existing runners, fixtures and factories; don't introduce a new test framework.

## What to test

For each acceptance criterion:

- **The main path** with realistic values.
- **Boundaries:** zero, one, the limit, one over the limit, empty strings, null or missing fields.
- **Error paths:** invalid input, unauthorized user, a dependency failing (mock or fake it), timeouts.
- **State:** the same action twice (idempotency), concurrent updates if the change involves shared records.
- **For a defect:** a regression test that reproduces the original report. Run it **without** the fix and see it fail, then with the fix and see it pass.

## Test quality rules

- **One behaviour per test,** named for the behaviour: `rejects_upload_over_20mb`, not `test_upload_3`.
- **Arrange, act, assert,** with meaningful assertions: check the result and the side effects, not just "no exception".
- **Deterministic:** no real network, no reliance on the current time, random values or test order. Inject clocks and seeds; fake external services.
- **No sleeps:** wait for a condition, not a duration.
- **Fast and isolated:** each test sets up and cleans up its own data.
- **Don't test the framework** or private implementation details; test behaviour through the public interface, so refactors don't break tests.
- **Never weaken or delete an existing test** to make it pass without saying so and why.

## Run

1. Run the new and changed tests.
2. Run the tests for the affected module or package.
3. Run the project's full check command if it's reasonably fast (look in `AGENTS.md`, `package.json`, `Makefile`, CI config).
4. If something fails that you didn't touch, check it against the baseline before calling it pre-existing.

## Report

```
Tests added/changed: <paths, one line each with what they cover>
Commands: <command → passed / failed (counts)>
Regression test fails without the fix: yes | not applicable
Not covered here: <behaviour left for independent testing, and why>
Flaky or skipped: <tests and reasons, or "none">
```
