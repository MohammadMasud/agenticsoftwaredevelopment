# Design: <title>

**Status:** draft | in review | approved   **Author:** <name/agent>   **Date:** <YYYY-MM-DD>
**Requirements:** <IDs or link>   **Reviewers:** <names>

## 1. Problem
What must change, for whom, and why now. One paragraph. List the acceptance criteria this design satisfies.

## 2. Current state
Entry points, data owners, callers and tests involved, with file references (`path:line`). A short diagram if more than three components are involved.

## 3. Options
| Option | Summary | Risk | Effort | Compatibility | Reversible? |
|---|---|---|---|---|---|
| A: extend existing | | | | | |
| B: | | | | | |

**Chosen:** <option>, because <reason>. **Rejected:** <option>, because <reason>.

## 4. Design
- **Interfaces:** exact signatures, routes, payloads or events, old vs new.
- **Data model:** tables/fields/indexes, defaults, constraints.
- **State transitions:** table of from → event → to (with who may trigger it).
- **Responsibilities:** which component does what.

## 5. Risks and decisions
| Area | Decision (or N/A + reason) |
|---|---|
| Contracts and compatibility | |
| Data and migration | |
| Failure modes and retries | |
| Concurrency | |
| Security and privacy | |
| Performance and cost | |
| Operability (logs, metrics, alerts) | |
| Rollout and rollback | |

## 6. Delivery plan
Ordered steps; each one deployable on its own. Mark the step after which rollback stops being trivial.

## 7. Verification
Behaviours, edge cases and failure cases to test, at which level (unit, integration, end-to-end), and test data needed.

## 8. Open questions
Numbered; each with an owner.
