---
name: review-requirements
description: Review requirements for gaps, ambiguity and contradictions before they are built, or check an implementation against its acceptance criteria and contracts after it is built. Produces findings ordered by severity with a clear ready / not-ready verdict.
---

# Review requirements, or an implementation against them

Two modes. Say which one you're doing at the top of the report.

- **Specification review:** are these requirements clear, complete and testable enough to build from?
- **Implementation review:** does the change do what the requirements say, and only that?

Read the project's instructions first (`AGENTS.md`, `CLAUDE.md`) for its spec locations, ID scheme and review conventions.

## Specification review

Check each requirement for:

1. **Testability:** could you write a pass/fail check? Flag vague words: fast, easy, intuitive, appropriate, robust, etc., and/or, as needed, should, may, TBD.
2. **Ambiguity:** two readers could build different things (unclear actor, unclear "it", undefined term, missing units).
3. **Completeness:** walk the gaps that are missed most often: permissions per role; empty, first-use and limit states; invalid input and its error behaviour; failure of dependencies and the state left behind; concurrent edits and double submission; delete and restore effects on related data; notifications and audit; time zones, currency, accessibility; migration of existing data and users.
4. **Consistency:** contradictions with other requirements, existing specs, current behaviour (unless the change is marked intentional), or the design.
5. **Feasibility and scope:** hidden large work ("support all file types"), requirements that dictate implementation without need, and items that belong out of scope.
6. **Traceability:** a stable ID and a source for each requirement.

## Implementation review

1. Build a table: each acceptance criterion → the code path that implements it (`path:line`) → the test or evidence that shows it works.
2. Mark each criterion **met**, **not met**, **partly met** or **no evidence**. "The code looks right" is not evidence; a test, a run or an observed result is.
3. Look for **unrequested behaviour changes:** callers affected, changed defaults, removed fields, changed error messages that clients parse.
4. Check the material edges: permissions on every new path, failure handling, compatibility with existing data and clients.

## Severity

| Severity | Meaning |
|---|---|
| **Blocker** | would cause building the wrong thing, data loss, a security hole, or a criterion clearly not met |
| **Major** | a real gap or ambiguity that will cause rework or a defect |
| **Minor** | clarity, wording, a missing low-risk edge |

## Report

```
Mode: specification | implementation    Scope: <IDs, files or PR>
Verdict: ready | ready after the blocker/major fixes below | not ready

| # | Severity | Location | Finding | Why it matters | Suggested fix |
|---|---|---|---|---|---|

Criteria without evidence: <IDs, and the check that would settle each>
```

For specification findings, the suggested fix is the rewritten requirement text. For implementation findings, it's the expected behaviour and the check that would show it.

## Rules

- Order findings by severity, then by position.
- Each finding is specific and actionable; no "consider improving clarity".
- Don't rewrite the whole document. Review it.
- Don't pass a criterion on intent alone; say what evidence is missing.
