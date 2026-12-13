---
name: release-operations
description: Plan or carry out an authorized software deployment, restart, rollback, or recovery using project runbooks.
---

# Operate a release or recovery

Confirm the intended target and context before acting. Check the revision or immutable artifact against verification evidence. Identify migration or data implications, readiness signals, a smoke check, and the runbook's recovery trigger.

Apply only authorized changes to that target. If a step fails, diagnose from observed state and use the runbook's retry or recovery criteria. Report the target, exact release identity, commands executed, readiness and smoke results, and any recovery action taken.
