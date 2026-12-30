---
name: write-requirements
description: Draft or revise software requirements with testable acceptance criteria before design or implementation starts, for a new feature, a change to existing behaviour, or a defect whose expected behaviour is unclear. Produces numbered requirements that a developer can build against and a tester can verify.
---

# Write requirements

Good requirements say **what** the system must do and how anyone can tell it does, without dictating **how** it's built. Every requirement must be checkable against the running system or a contract test.

## Before you start

- Find what already exists: the project's specs (`docs/requirements*`, `docs/specs*`, product docs), the current behaviour in the code, related tickets. Read the project's instructions (`AGENTS.md`, `CLAUDE.md`) for its format and ID scheme; otherwise use [references/requirements-template.md](references/requirements-template.md).
- Identify the **actors** (user roles, admins, other systems) and the **goal** behind the request. If the goal is unclear, ask one question before writing: "What should a user be able to do afterwards that they can't now?"

## Process

1. **Scope:** write one sentence of what's in scope and list what's explicitly out of scope.
2. **Current vs target:** where behaviour changes, record both, so the implementation and tests know which differences are intentional.
3. **Write requirements** as numbered statements, one behaviour each. Use this shape (EARS):
   - *Ubiquitous:* "The system shall <response>."
   - *Event:* "When <trigger>, the system shall <response>."
   - *State:* "While <state>, the system shall <response>."
   - *Unwanted behaviour:* "If <condition>, then the system shall <response>."
   - *Optional feature:* "Where <feature is enabled>, the system shall <response>."
4. **Acceptance criteria** for each requirement, in Given / When / Then form, with concrete values ("Given a cart with 3 items totalling $40...").
5. **Cover the edges** with the checklist below.
6. **Non-functional requirements** with numbers: latency (p95 < 300 ms at 50 requests/s), limits (max 20 MB upload), availability, accessibility level (WCAG 2.2 AA), retention.
7. **Assumptions and open questions,** each numbered with an owner. Don't silently decide product questions.
8. Run the `review-requirements` skill on your own draft, or hand it to a reviewer.

## Edge checklist

- **Permissions:** which roles can do it, and what others see (hidden, disabled, 403).
- **Empty, first-use and maximum states:** no data yet, one item, the limit, over the limit.
- **Invalid input:** each field's rules and the exact error behaviour.
- **Failure:** a dependency is down, a payment fails, the network drops mid-action. What does the user see, and what state is left behind?
- **Concurrency:** two people edit the same thing; the same action submitted twice.
- **Lifecycle:** create, edit, cancel, delete or archive, restore. What happens to related data?
- **Notifications and audit:** who is told, and what is recorded.
- **Internationalization, time zones, currencies, accessibility** where relevant.
- **Migration:** what happens to existing data and users when this ships.

## Quality rules

- **Testable:** a tester could write a pass/fail check from it. Ban vague words: fast, easy, user-friendly, appropriate, etc., and/or, as needed, should (use "shall").
- **Atomic:** one behaviour per requirement; split on "and".
- **Implementation-free:** no table names, frameworks or class names unless they're an external contract.
- **Stable IDs:** never renumber existing requirements; retire an ID rather than reuse it.
- **Traceable:** link each requirement to its source (ticket, user research, regulation).

## Hand off

```
Requirements: <IDs and location>
New / changed / retired: <IDs>
Behaviour changes vs today: <list>
Open questions: <numbered, with owners>
Verify first: <the acceptance criteria with the highest risk>
```

## Done when

- Every requirement has at least one acceptance criterion with concrete values.
- The edge checklist has been walked; skipped items say why.
- No open question is hidden inside a requirement.
