---
name: regression-testing
description: Independently test acceptance criteria and related existing behavior on an integrated change.
---

# Verify regressions

Identify the revision or workspace snapshot under test, the environment, and the relevant acceptance criteria. Prioritize changed entry points, adjacent workflows, and data created before the change. Use isolated fixtures or approved test accounts.

For a failure, record the setup, steps, expected and observed result, and minimal evidence. Track pass, failure, blocked, and unrun cases separately. If a fix arrives, retest the failed case and related behavior on the updated snapshot.
