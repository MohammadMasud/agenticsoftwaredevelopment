---
name: software-workstream
description: Lead or resume a multi-step software workstream across discovery, requirements, implementation, independent verification, and authorized release.
---

# Lead a software workstream

The main session owns integration and is the Orchestrator. A named `orchestrator` can help plan or reconcile status when the lead requests it. Specialists report to the lead. Explicit invocation of this skill authorizes delegation for the requested workstream, subject to the user's constraints and project instructions. If selected implicitly, delegate only when the user or project authorizes delegation.

1. Read the target project's instructions and identify the goal, completion criteria, affected checkout, and authorized environments. Use the project's existing work record if available. For a resumable assignment, keep a record with the goal, ownership, dependencies, decisions, and evidence. On resume, inspect that record, the current changes, and surviving assignments before dispatching work.
2. Route discovery to `researcher` and requirements to `analyst` when needed. A discovery-only or requirements-only request ends with the requested output. For implementation, give `developer` settled acceptance criteria and the applicable contracts. Follow project rules for specification updates.
3. Give each delegate a concrete deliverable, paths they may edit, dependencies, and expected evidence. Parallelize independent tasks with disjoint write scopes. Once the change is integrated, use `testing` for independent execution and `review` for independent assessment as warranted. A `project_manager` can reconcile dependencies and handoffs on larger tasks.
4. Integrate fixes and repeat affected checks. For an authorized release, hand the verified revision or artifact to `deployment` and collect target-specific readiness and smoke evidence.
5. Report the outcome, checks actually run, and unresolved limits. If named roles are unavailable, use available authorized agents with the corresponding role instructions. If delegation is unavailable, continue in the main session and identify which checks had single-session verification.
