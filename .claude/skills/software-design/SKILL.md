---
name: software-design
description: Design a feature, fix or refactor before implementing it when the change touches interfaces, stored data, state transitions, component boundaries or other teams' code. Produces a reviewable design note (or an ADR for lasting decisions). Not needed for a local change that no caller or stored data depends on.
---

# Design a software change

The goal is a short design that a reviewer can approve and a developer can implement without guessing. Prefer the smallest design that meets the acceptance criteria, and make every risk explicit rather than discovering it in production.

## Before you start

- Get the acceptance criteria. If there are none, stop and ask, or use the `write-requirements` skill first. A design without criteria can't be judged.
- Read the project's instructions (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`) and existing design records (`docs/`, `adr/`, `docs/architecture*`). Follow the project's template if it has one; otherwise use [references/design-template.md](references/design-template.md).

## Size the design

| The change... | Produce |
|---|---|
| stays inside one module, no public interface or stored data changes | no design document: a 3–5 line plan in the handoff |
| changes an interface, schema, event, config or cross-module flow | a design note (template), usually 1–2 pages |
| sets a lasting direction: new dependency, datastore, protocol, service split, security model | a design note **and** an ADR ([references/adr-template.md](references/adr-template.md)) |

## Process

1. **Map the current state from the code, not memory.** List the entry points (routes, handlers, jobs, CLI), who owns the data, every caller of what will change, and the tests that cover it. Cite files (`path:line`).
2. **State the problem in one paragraph:** what must change, for whom, and which acceptance criteria it satisfies.
3. **Generate options.** For a design-note-sized change, write at least two real options (one is usually "extend what exists"). Compare them on the criteria that matter here: risk, effort, compatibility, operability. Pick one and say why the others lose.
4. **Specify the chosen design:** changed interfaces with exact signatures or payloads, data model changes, state transitions (a small table or diagram), and where each responsibility lives.
5. **Walk the risk checklist below.** Every item gets a decision or "not applicable because...". Unanswered items are open questions, listed explicitly.
6. **Plan the delivery:** the order of changes so that every intermediate state is deployable (see "expand and contract"), and what must be verified at each step.
7. **Hand off** (format below).

## Risk checklist

- **Contracts and compatibility:** who calls this (UI, other services, mobile apps that can't be force-updated, scripts, partners)? Can old and new versions run side by side during a deploy? Are payload changes additive?
- **Data:** schema change, backfill of existing rows, migration duration on real volumes, locking, default values, reversibility. Destructive changes use **expand and contract**: add the new shape, write both, migrate readers, then remove the old shape in a later release.
- **Failure modes:** timeouts, retries (are operations idempotent?), partial failure halfway through a multi-step flow, duplicate or out-of-order events, a dependency being down.
- **Concurrency:** two users or workers acting on the same record; race between check and update.
- **Security and privacy:** authorization on every new path, input validation, new personal data stored or logged, secrets handling, audit trail.
- **Performance and cost:** expected volume, new queries (indexes?), N+1 calls, payload size, caching and invalidation.
- **Operability:** logs, metrics and alerts that show it's working; how support would diagnose a failure.
- **Rollout and rollback:** feature flag or staged rollout? What exactly happens on rollback, especially to data already written by the new version?
- **Testing:** what proves it works at the unit, integration and end-to-end levels; what needs test data.

## Decision rules

- Reuse existing patterns and abstractions unless the design note explains why they don't fit.
- If a change needs a breaking contract change, ask the owner of the contract before designing around it.
- If two options are close, choose the one that is easier to reverse.
- Escalate to the user before proceeding when the design needs a new paid service, a new datastore, a change to security boundaries, or deleting data.

## Hand off

```
Design: <title> (<link to note or ADR, or "inline plan">)
Decision: <chosen option in one sentence>
Changes: <components and interfaces, with paths>
Delivery order: <steps, each deployable>
Verify: <behaviours and failure cases the tests must cover>
Open questions: <list, or "none">
```

## Done when

- Every acceptance criterion maps to part of the design.
- Every risk-checklist item has a decision or a reason it doesn't apply.
- Every intermediate deploy state is safe, and rollback is described.
- A developer could implement it without asking what you meant.

## Common mistakes

- Designing from how the code "probably" works instead of reading it.
- One option presented as the only option.
- Forgetting existing data: the new code works, the old rows break it.
- "We'll add monitoring later."
- A design document longer than the change needs. Size it with the table above.
