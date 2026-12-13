# Codex Dev Workflow

A reusable set of Codex agents and skills for building and maintaining software. Use the full workstream to coordinate a feature, or invoke one role or skill for a focused assignment. The definitions work with your project's own stack, commands, and release process.

## Install in a project

Use a current Codex client that supports custom agents and skills. The installer uses Python 3.7 or later and the standard library.

```sh
python3 /path/to/codex-dev-workflow/install.py --dry-run /path/to/your-project
python3 /path/to/codex-dev-workflow/install.py /path/to/your-project
```

The installer adds agent TOML files under `.codex/agents/` and skill manifests under `.agents/skills/`. It skips identical files and reports conflicts before copying. You can also copy the manifests to those directories manually. Commit the installed definitions to share them with project collaborators.

Start a new Codex session from the target project. In your project's `AGENTS.md`, document the build and test commands, where requirements live if applicable, and any rules for releases or test environments. Codex uses those instructions alongside the installed definitions.

## Use it

To run a feature workstream, invoke the skill in the main session. The main session coordinates the roles and owns the final result.

```text
$software-workstream Add CSV export to the reports page. Use independent review and regression testing, and verify the integrated change locally.
```

To request a single role or skill, try one of these prompts.

```text
Ask the researcher agent to rank improvements to onboarding using the product docs and current UI.
Ask the review agent to review this branch against its acceptance criteria.
$regression-testing Verify the checkout flow on the current branch against the existing test plan.
```

The `orchestrator` agent is also available for a coordination assignment, such as planning a multi-agent handoff. The lead session dispatches specialists directly. Workstreams run in the active Codex session. Deployments require an authorized target and scope.

## Agents and skills

| Agent | Responsibility | Skills |
| --- | --- | --- |
| `orchestrator` | Workstream coordination and integration | `$software-workstream` |
| `analyst` | Requirements and acceptance criteria | `$write-requirements`, `$review-requirements` |
| `developer` | Design, implementation, and focused verification | `$software-design`, `$implement-change`, `$developer-testing` |
| `testing` | Independent verification | `$regression-testing`, `$performance-testing`, `$defensive-review` |
| `review` | Independent specification and change review | `$review-requirements` |
| `project_manager` | Dependencies, decisions, and delivery evidence | Uses the workstream record when available |
| `deployment` | Releases and recovery | `$release-operations` |
| `researcher` | Evidence-based improvement proposals | `$software-research` |

The definitions use Codex's native project-scoped discovery. [Custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Skills](https://learn.chatgpt.com/docs/build-skills)

## License

[MIT](LICENSE)
