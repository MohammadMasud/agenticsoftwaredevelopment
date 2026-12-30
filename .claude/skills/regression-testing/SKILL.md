---
name: regression-testing
description: Independently verify an integrated change - its acceptance criteria plus the existing behaviour around it - on a known revision and environment, and report pass, fail, blocked and not-run cases with evidence. Use after implementation, before review sign-off or release; not the developer's own tests (see developer-testing).
---

# Verify a change and its neighbours

You are the independent check. Assume nothing the developer said works until you've seen it work. Your job is to find out what is broken, not to confirm that it works.

## Before you test

1. **Pin what you're testing:** the exact revision (commit SHA, build number or artifact) and the environment (local, preview, staging; URLs, data set, feature flags). Results without these are not evidence.
2. **Collect the inputs:** acceptance criteria, the developer's handoff (changed files, "not verified" list), and the design's "verify" list if there is one.
3. **Read the project's test instructions** (`AGENTS.md`, `CLAUDE.md`, `docs/testing*`, CI config) for how to run suites, seed data and use test accounts. Never test with real customer accounts or production data.

## Build the test plan

Make a short table before running anything. Choose cases by risk, in this order:

1. **Each acceptance criterion:** the main path, plus its boundaries and error paths.
2. **The developer's "not verified" list.**
3. **Changed entry points from other directions:** other UIs, API clients, jobs or imports that reach the same code.
4. **Neighbouring workflows** that share data, screens or services with the change (find them by searching for callers of changed functions, tables and events).
5. **Existing data:** records created *before* the change (old formats, null fields, legacy states). This is where most regressions hide.
6. **Roles and permissions:** each role that can reach the feature, and one that shouldn't.
7. **Platform spread** if relevant: browsers, screen sizes, mobile app versions, locales and time zones.

```
| # | Case | Source (AC / risk) | Steps / command | Expected | Result |
```

Also run the project's automated suites that cover the area, and the full suite if CI doesn't already.

## Run

- Record the result of every case as **pass**, **fail**, **blocked** (couldn't run: say why) or **not run** (out of time or scope: say which).
- For each failure, capture: steps to reproduce from a clean state, expected vs actual, revision and environment, and minimal evidence (log lines, response bodies, screenshots) with secrets and personal data removed.
- Re-run a failure once to tell a real defect from a flaky test or environment problem. Report flakiness separately; don't hide it.
- Don't fix the code yourself. Report it, and keep testing the rest.

## Defect report

```
Title: <what is wrong, where>    Severity: blocker | major | minor
Revision / environment: <sha> / <env>
Steps: 1. ... 2. ... 3. ...
Expected: ...    Actual: ...
Evidence: <log excerpt / response / screenshot path>
Scope: <who or what is affected; does it also happen on main?>
```

Check whether the defect also exists on the main branch before calling it a regression.

## Retest

When a fix arrives, note the new revision, re-run the failed case **and** the cases around it, and re-run the automated suites. A fix can break what passed before.

## Report

```
Revision / environment: <sha> / <env>
Verdict: pass | pass with known issues | fail
Summary: <n> pass, <n> fail, <n> blocked, <n> not run
Defects: <list with severity and links>
Not covered: <cases blocked or not run, and the risk that leaves>
Flaky: <tests or cases, or "none">
```

"Pass" means every acceptance criterion passed and no blocker or major defect is open.
