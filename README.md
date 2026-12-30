# Development Workflow for Codex and Claude Code

A reusable set of agents and skills for building and maintaining software with Codex or Claude Code. Use the full workstream to coordinate a feature, or invoke one role or skill for a focused assignment. The definitions work with your project's stack, commands, and release process.

## Install in a project

Use a current client that supports project agents and skills. Run the installer from this repository with Python 3.7 or later.

```sh
python3 install.py --client both --dry-run /path/to/your-project
python3 install.py --client both /path/to/your-project
```

Use `--client claude` or `--client codex` for a single client. Omitting `--client` selects Codex. The installer skips identical files and reports conflicts before copying. You can also copy the directories below into your project manually and commit them to share with collaborators.

| Client | Agent directory | Skill directory |
| --- | --- | --- |
| Codex | `.codex/agents/` | `.agents/skills/` |
| Claude Code | `.claude/agents/` | `.claude/skills/` |

Start a new session from the target project. Document your build and test commands, requirements, and release rules in `AGENTS.md`. If the project uses `CLAUDE.md`, it can import the shared instructions with `@AGENTS.md`. Current Claude Code versions also support loading `AGENTS.md` directly when `CLAUDE.md` and `CLAUDE.local.md` are absent. [Claude Code project instructions](https://code.claude.com/docs/en/memory#agentsmd)

## Use it

To run a feature workstream, invoke the skill in the main session. That session coordinates the roles and integrates the final result.

| Client | Example prompt |
| --- | --- |
| Codex | `$software-workstream Add CSV export to reports. Run independent review and regression testing locally.` |
| Claude Code | `/software-workstream Add CSV export to reports. Run independent review and regression testing locally.` |

To request a single role or skill, try one of these prompts.

```text
Ask the researcher agent to rank improvements to onboarding using the product docs and current UI.
Ask the review agent to review this branch against its acceptance criteria.
```

To invoke a skill directly, use `$regression-testing` in Codex or `/regression-testing` in Claude Code and describe the flow to verify.

The `orchestrator` agent is also available for a coordination assignment, such as planning a multi-agent handoff. The lead session dispatches specialists directly. Workstreams run in the active Codex session. Deployments require an authorized target and scope.

## Agents and skills

| Agent | Responsibility | Skills |
| --- | --- | --- |
| `orchestrator` | Workstream coordination and integration | `$software-workstream` |
| `analyst` | Requirements and acceptance criteria | `$write-requirements`, `$review-requirements` |
| `developer` | Design, implementation, and focused verification | `$software-design`, `$implement-change`, `$developer-testing` |
| `testing` | Independent verification | `$regression-testing`, `$performance-testing`, `$defensive-review` |
| `review` | Independent specification and change review | `$review-requirements` |
| `project_manager` (Codex), `project-manager` (Claude Code) | Dependencies, decisions, and delivery evidence | Uses the workstream record when available |
| `deployment` | Releases and recovery | `$release-operations` |
| `researcher` | Evidence-based improvement proposals | `$software-research` |

### What each skill gives the agent

Each skill adds structure the model wouldn't apply on its own: a process, checklists of what is usually missed, decision rules, a fixed hand-off format, and a "done when" bar. Six skills include templates in a `references/` folder:

| Skill | Adds | Templates |
| --- | --- | --- |
| `software-workstream` | sizing (small, medium, large), five quality gates, assignment format, escalation rules | workstream record |
| `write-requirements` | EARS requirement shapes, Given/When/Then criteria, edge checklist, quality rules | requirements document |
| `review-requirements` | specification and implementation modes, severity scale, criterion-to-evidence table | |
| `software-design` | design sizing, options comparison, nine-area risk checklist, expand-and-contract migrations | design note, ADR |
| `implement-change` | baseline first, reproduce defects first, pre-handoff checklist | |
| `developer-testing` | test-level choice, boundary and error cases, test quality rules | |
| `regression-testing` | risk-ordered test plan, defect report format, retest rules | |
| `performance-testing` | one question per test, workload and load models, variability rules | performance test plan |
| `defensive-review` | attack-surface map, eleven-area checklist, severity and confirmed/suspected rating | |
| `release-operations` | authorization and context checks, pre-flight checklist, rollback triggers and point of no return | release plan |
| `software-research` | evidence sources, fact vs inference, RICE/ICE ranking, measurable outcomes | research report |

Both clients use native project-scoped discovery. [Codex agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code agents](https://code.claude.com/docs/en/sub-agents) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Maintain the definitions

Edit agent instructions in `.codex/agents/` and skills in `.agents/skills/`, including each skill's `references/` folder. Use Python 3.11 or later (or an older Python with `pip install tomli`) to regenerate the native Claude Code files, then commit both sets. The sync command copies whole skill folders and translates skill invocations and agent aliases to Claude Code conventions.

```sh
python3 sync_claude.py
python3 sync_claude.py --check
```

## License

[MIT](LICENSE)
