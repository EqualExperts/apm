# ECC Engineering Stack

An experimental selection of independently installable skills adapted from [ECC v2.2.3](https://github.com/affaan-m/ECC/tree/c05b2d6614f62f6db0047669aa4eefb223d478f9). The Equal Experts APM maintainers maintain the adaptations. Each package includes the upstream MIT notice and provenance.

| Skill | When to use it |
| --- | --- |
| [ECC API Design](../../.apm/skills/ecc-api-design/SKILL.md) | Design or review a REST contract, including pagination, errors and compatibility. |
| [ECC Database Migrations](../../.apm/skills/ecc-database-migrations/SKILL.md) | Plan or review a staged schema or data change. |
| [ECC Architecture Decision Records](../../.apm/skills/ecc-architecture-decision-records/SKILL.md) | Record a durable choice, alternatives, consequences and review conditions. |
| [ECC Web Accessibility](../../.apm/skills/ecc-frontend-a11y/SKILL.md) | Review web forms and controls for keyboard and assistive technology use. |
| [ECC Docker Patterns](../../.apm/skills/ecc-docker-patterns/SKILL.md) | Review container builds, Compose networking, persistence and readiness. |
| [ECC Python Testing](../../.apm/skills/ecc-python-testing/SKILL.md) | Design pytest cases, fixtures and focused checks. |
| [ECC Session Handoff](../../.apm/skills/ecc-handoff/SKILL.md) | Save or resume an explicitly selected workstream across harnesses. |
| [ECC Deployment Patterns](../../.apm/skills/ecc-deployment-patterns/SKILL.md) | Design a measured rollout and recovery plan. |
| [ECC End-to-End Testing](../../.apm/skills/ecc-e2e-testing/SKILL.md) | Cover critical browser journeys and investigate flaky tests. |
| [ECC PostgreSQL Query Design](../../.apm/skills/ecc-postgres-patterns/SKILL.md) | Review query plans, index trade-offs and authorization assumptions. |
| [ECC Documentation Lookup](../../.apm/skills/ecc-documentation-lookup/SKILL.md) | Find version-appropriate primary documentation. |
| [ECC Change Review](../../.apm/skills/ecc-change-review/SKILL.md) | Inspect a change for correctness, regressions and evidence gaps. |

Select the stack in the catalogue to generate one command per skill, or choose individual skills. For a reproducible install, replace `PROVIDER_COMMIT_OR_TAG` with an Equal Experts marketplace revision containing the stack. Select the target used by the consuming project.

```shell
apm marketplace add EqualExperts/apm --name equal-experts-apm --ref PROVIDER_COMMIT_OR_TAG
apm install ecc-api-design@equal-experts-apm --target codex
```

Pair Python Testing with the [EE TDD Stack](tdd.md) when the work also needs a broader red–green–refactor, debugging or verification workflow. Pair Architecture Decision Records with the [EE SDD Stack](sdd.md) when the decision belongs in a specification-driven delivery. Reuse the project's tests, architecture records and conventions.

## Optional runtime packages

The engineering stack supplies skills. Install each of these separately when the consuming project needs the runtime capability.

| Package | What it enables |
| --- | --- |
| [ECC Session Runtime](../../.apm/runtime/ecc-session-runtime/README.md) | Session-start hook and project-owned handoff notes, build diagnostics and delivery-planning agents, handoff and planning prompts, and scoped instructions. |
| [ECC Browser MCP](../../.apm/runtime/ecc-browser-mcp/README.md) | A pinned Chrome DevTools MCP server with an isolated browser profile for testing. |
| [ECC Docs MCP](../../.apm/runtime/ecc-docs-mcp/README.md) | A pinned Context7 server for public library documentation lookup. |

## Harness coverage

| APM targets | Package coverage |
| --- | --- |
| `claude`, `codex`, `copilot`, `cursor`, `gemini`, `antigravity` | Engineering skills, Session Runtime with native hook configuration, and both MCP packages. Agent and command placement varies by target. |
| `opencode` | Engineering skills, Session Runtime agents and commands, and both MCP packages. OpenCode has no APM hook primitive. |
| `hermes`, `kiro`, `openclaw` | Portable engineering skills. OpenClaw requires enabling APM's experimental target in the consumer. |

Select a target explicitly, including on frozen installs for OpenClaw. For Antigravity, install at least one skill first so the project has `.agents/` for MCP deployment. Use [ECC Session Handoff](../../.apm/skills/ecc-handoff/SKILL.md) when the harness does not expose the handoff prompt. See the [APM target matrix](https://microsoft.github.io/apm/reference/targets-matrix/) for the file destinations and the [upstream ECC matrix](https://github.com/affaan-m/ECC/blob/v2.2.3/README.md#platform-support) for coverage beyond EE APM. ECC's Zed, Qwen, Kimi, CodeBuddy and JoyCode adapters do not have dedicated targets in the tested APM releases. Check each package's prerequisites and the harness's trust controls before enabling executables.

## Verification

APM 0.38.1 and 0.39.1 installed the stack from a pinned local marketplace in disposable Linux Git projects. All ten targets above passed frozen replay and `apm audit`. The six targets that received a hook passed direct checks of the installed command with and without a handoff note.

- Claude Code 2.1.332 ran the project hook and reported its output. Codex 0.172.0, Copilot CLI 1.0.117, Gemini CLI 0.70.0 and Antigravity CLI 1.5.19 included the reminder in model requests sent to localhost fixtures.
- Cursor CLI 2026.11.22-e9042b2 ran the installed hook in two signed-in agent sessions. Cursor returned `.ecc/session.md` when the note existed and received no hook reminder when it was absent.
- OpenCode 1.19.6 discovered all 12 skills and loaded both MCP definitions. A standalone Chrome DevTools MCP check opened and inspected a synthetic page in headless Chromium. The installed Context7 command resolved pytest and retrieved public documentation.

## Reviewing additional ECC capabilities

Use the pinned [profiles](https://github.com/affaan-m/ECC/blob/v2.2.3/manifests/install-profiles.json) and [modules](https://github.com/affaan-m/ECC/blob/v2.2.3/manifests/install-modules.json) to identify a capability and its dependencies. Compare it with existing EE guidance first. For a portable addition, review the source and references at the pinned revision, record changes and attribution, and verify installation and a representative task. Add an agent or prompt when a concrete workflow requires it and the target supports its primitive. Evaluate hooks, command runtimes, persistent memory, MCP and hosted services separately for configuration scope, permissions and data handling. Record which version and harness were tested.
