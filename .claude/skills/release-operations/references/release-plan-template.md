# Release plan: <service> <version>

**Target:** <environment / cluster / account / region>   **Authorized by:** <name, date>
**Artifact:** <image digest or build ID>   **Tested in:** <environment, report link>
**Window:** <date, time, time zone>   **Operator:** <who>   **Watcher / approver:** <who>

## Changes
- Code: <summary, PRs>
- Migrations: <list; backward compatible? duration on prod-size data?>
- Config / secrets / flags: <list>
- Dependencies deployed first: <list>

## Health signals (normal values now)
| Signal | Where | Normal | Rollback trigger |
|---|---|---|---|
| Error rate | | | > <n>% for <m> min |
| p95 latency | | | > <n> ms |
| <business metric> | | | |

## Steps
| # | Step | Command / action | Check | Reversible? |
|---|---|---|---|---|

**Point of no return:** step <n>, because <reason>. Needs explicit go from <who>.

## Rollback
Trigger: <conditions>.
How: <exact commands>.
Data written by the new version: <what happens to it>.

## Smoke checks
1. <critical path and expected result>
