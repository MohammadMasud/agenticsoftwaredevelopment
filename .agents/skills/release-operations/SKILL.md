---
name: release-operations
description: Plan and carry out an authorized deployment, rollback, restart or recovery of a software system - with a pre-flight check, a written rollback plan, staged rollout, health verification and a release record. Use only for targets and environments the user has explicitly authorized; follow the project's runbook when it has one.
---

# Release, roll back or recover

Releases fail in predictable ways: the wrong artifact, the wrong target, an irreversible migration, or nobody watching afterwards. This skill exists to prevent each of those. **Never act on an environment you weren't explicitly authorized to change**, and stop to ask whenever the situation doesn't match the plan.

## 1. Confirm authority and target

- The **exact target**: environment, cluster or account, region, service. Check the active context in your tools (`kubectl config current-context`, cloud profile, `terraform workspace show`) matches it **before every command**. Most production accidents are commands run against the wrong context.
- **Who authorized** this release and for which environment. Production needs explicit approval for this specific release.
- **The runbook:** read the project's deploy docs (`docs/deploy*`, `RUNBOOK.md`, `AGENTS.md`, CI/CD pipeline config). If the project deploys through a pipeline, use the pipeline rather than running steps by hand.
- **Timing:** avoid freeze windows, peak traffic and the end of the day before nobody is around.

## 2. Pre-flight checklist

- [ ] The artifact is **immutable and identified** (image digest, version tag, build number), and it is the same one that passed testing. Not "latest", not a rebuild.
- [ ] Testing and review evidence exists for that artifact (regression-testing report, CI run).
- [ ] **Migrations:** each is backward compatible with the currently running version (old code must keep working during and after the migration), tested on production-like data, with a known duration. Destructive steps (drop, rename) are deferred to a later release.
- [ ] **Config and secrets** the new version needs exist in the target environment.
- [ ] **Dependencies:** services, queues or APIs the new version calls are deployed first and compatible.
- [ ] **Rollback plan written down** (step 3), including the point of no return.
- [ ] **Health signals identified:** dashboards, error rate, latency, key business metrics, and their normal values right now.
- [ ] A backup or snapshot exists if data could be affected, and you know how to restore it.

Write the plan with [references/release-plan-template.md](references/release-plan-template.md).

## 3. Rollback plan

Decide **before** deploying:
- **Triggers:** for example "error rate above 2% for 5 minutes, p95 above 800 ms, any failed smoke check, or any data integrity alert".
- **How:** redeploy the previous artifact (by digest), flip the feature flag off, or route traffic back. Write the exact command.
- **Data:** what happens to data written by the new version if you roll back. If rollback is impossible after a migration step, mark that **point of no return** and get explicit approval to pass it.

## 4. Deploy

- **Staged rollout** where the platform supports it: canary or small percentage, then watch, then widen. For feature-flagged changes, deploy dark and enable separately.
- Run each step, check its result, and **stop on anything unexpected.** Don't improvise fixes in production; if something isn't in the plan, roll back or ask.
- Log every command you run, with timestamps.

## 5. Verify

- **Readiness:** instances healthy, the new version actually serving (check the version endpoint or image digest; don't assume).
- **Smoke test:** the critical user paths (sign in, the main transaction, the changed feature) with a test account.
- **Watch the health signals** for an agreed period (typically 15–30 minutes, longer for slow-burn risks like queues and batch jobs). Compare to the pre-release values.
- Trigger hit → **roll back first, diagnose afterwards.**

## 6. Recovery (when something is already broken)

1. **Stabilize first:** roll back, disable the flag, scale up, or fail over, whichever restores service fastest and is in the runbook.
2. Communicate status to whoever the project names (incident channel, on-call).
3. Preserve evidence: logs, metrics, timeline.
4. Only then diagnose the root cause. Record it for a post-incident review.

## Release record

```
Release: <service> <version / digest> → <environment>    Authorized by: <who>
Started / finished: <times, with time zone>
Steps: <commands run, in order, with results>
Migrations: <applied, duration>
Verification: <readiness, smoke results, health signals vs baseline>
Outcome: success | rolled back (trigger, time) | partial (details)
Follow-ups: <cleanup, deferred migration steps, incidents>
```
