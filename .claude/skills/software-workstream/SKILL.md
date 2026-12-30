---
name: software-workstream
description: Lead or resume a multi-step software workstream - discovery, requirements, design, implementation, independent testing and review, and an authorized release - by routing work to the specialist roles, keeping a written record, and enforcing quality gates between phases. Use for a feature or fix that needs more than one role; for a single focused task, use the matching skill directly.
---

# Lead a software workstream

The main session is the **lead**: it owns the plan, the record, integration and the final report. Specialists do the work and report back to the lead. A named `orchestrator` agent can help plan or reconcile status when the lead asks, but doesn't replace the lead.

Explicit invocation of this skill authorizes delegation for the requested workstream, within the user's constraints and the project's instructions. If this skill was selected implicitly, delegate only when the user or project allows it.

## Roles

| Role | Use for | Skills |
|---|---|---|
| `researcher` | discovery: what to build and why | software-research |
| `analyst` | requirements and acceptance criteria | write-requirements, review-requirements |
| `developer` | design, implementation, own tests | software-design, implement-change, developer-testing |
| `testing` | independent verification, performance, security | regression-testing, performance-testing, defensive-review |
| `review` | independent review of specs and the integrated change | review-requirements |
| `project-manager` | dependencies, blockers, decisions, status on larger streams | the workstream record |
| `deployment` | authorized releases, rollback, recovery | release-operations |

## 1. Start or resume

1. Read the project's instructions (`AGENTS.md`, `CLAUDE.md`) for build and test commands, conventions, spec locations and release rules.
2. Establish: the **goal**, the **definition of done**, the **checkout or branch**, which **environments** are authorized (and which are not), and constraints such as deadlines or paths that must not change.
3. **Size it** and choose the path:

| Size | Example | Path |
|---|---|---|
| **Small** | a bug with a clear cause, a copy change | developer (implement + test) → review |
| **Medium** | a feature in one area with clear intent | analyst → developer (design note, implement, test) → testing + review |
| **Large** | cross-cutting feature, unclear goal, data migration, new service | researcher → analyst → review of spec → developer design → review of design → implement → testing + review → deployment |

4. **Keep a workstream record** for anything above small, using [references/workstream-record-template.md](references/workstream-record-template.md), in the project's usual place (or `docs/workstreams/<name>.md`). **On resume:** read the record, the current diff and branch state, and any open assignments *before* dispatching anything new. Don't redo finished work.

## 2. Quality gates

Don't move to the next phase until its gate passes. Record each gate's result in the record.

| Gate | Passes when |
|---|---|
| **G1 Requirements ready** | every requirement has testable acceptance criteria; `review-requirements` (specification mode) has no blocker or major findings open; open questions answered or explicitly deferred by the user |
| **G2 Design ready** (medium/large) | design note covers every criterion and the risk checklist; reviewed; delivery order makes every step deployable |
| **G3 Implementation ready for testing** | the developer's checks pass; handoff lists files, behaviour and what is not verified |
| **G4 Verified** | `testing` reports pass on the integrated revision; `review` (implementation mode) has no blocker or major findings; for risky areas, `defensive-review` and `performance-testing` done as needed |
| **G5 Released** (only if authorized) | `deployment` reports readiness, smoke checks and healthy signals for the exact verified artifact |

A request for discovery only or requirements only ends at the requested output.

## 3. Delegate well

Every assignment states:

```
Role: <role>    Task: <deliverable in one sentence>
Inputs: <criteria IDs, design link, previous handoffs>
May edit: <paths>    Must not touch: <paths>
Depends on: <other assignments>    Done when: <evidence expected back>
Report: the skill's hand-off format
```

- **Parallelize** only tasks with disjoint write paths and no dependency (for example backend and frontend against an agreed contract; testing and review of the same revision).
- **Independence:** whoever wrote the code doesn't verify it. `testing` and `review` get the integrated revision, not the developer's word.
- **Pin revisions:** testing and review name the exact commit they checked.

## 4. Integrate and loop

- Merge the delegates' work, resolve conflicts, and re-run the affected checks yourself.
- For each defect or finding: send it to the `developer` with the evidence, then send the fix back to `testing` and `review` for the failed case **and** its neighbours. Track it in the record until closed.
- **Escalate to the user** when: requirements conflict; scope must grow; a gate can't pass without lowering the bar; a destructive data change, a new paid service or a security boundary change is needed; or the same defect fails a third time.

## 5. Release (only if authorized)

Hand `deployment` the exact verified artifact, the release-relevant parts of the design (migrations, flags, config), and the authorized target. Collect the release record.

## 6. Report

```
Goal: <one sentence>    Outcome: done | partly done | blocked
Gates: G1 ✓/✗ ... G5 ✓/✗/n.a.
Delivered: <changes, PRs, artifacts>
Evidence: <checks actually run by whom, with results>
Open items: <defects, deferred work, decisions pending, with owners>
Limits: <anything verified only in a single session or not at all>
```

If named roles are unavailable, use available agents with the matching role instructions. If delegation isn't available, do the phases yourself in order and say which checks lacked independent verification.
