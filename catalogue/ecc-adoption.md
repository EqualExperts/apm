# ECC adoption in EE APM

The catalogue adapts selected workflows from ECC v2.2.3 at commit `c05b2d6614f62f6db0047669aa4eefb223d478f9`. Each skill or runtime package identifies its upstream source and includes the MIT notice. The [upstream profiles](https://github.com/affaan-m/ECC/blob/v2.2.3/manifests/install-profiles.json) select from the [upstream modules](https://github.com/affaan-m/ECC/blob/v2.2.3/manifests/install-modules.json). EE APM packs use the catalogue's own named selections and contain independently installable packages.

Current catalogue links and install commands use names such as `engineering`, `api-design` and `session-runtime`. Projects using a revision with the original `ecc-` identifiers should update their package references and regenerate the consumer lockfile when moving to a revision with the new names.

| Upstream module | EE APM coverage |
| --- | --- |
| `framework-language`, `database`, `devops-infra` | [Engineering](stacks/engineering.md) covers API contracts, accessibility, containers, deployment, pytest and database work. [Platform Reliability](stacks/platform-reliability.md) adds workload review, canary observation and benchmarking. [Data and ML](stacks/data-ml.md) adds Redis review. These are selected adaptations. |
| `workflow-quality`, `optimization-workflows`, `agentic-patterns` | [Delivery Assurance](stacks/delivery-assurance.md) covers onboarding, documentation governance and delivery evidence. [Agent Operations](stacks/agent-operations.md) covers operational controls, evaluations and cost. Platform Reliability and Data and ML also cover benchmarking and data throughput. Use the existing [EE TDD Stack](stacks/tdd.md) for its test, debugging and verification workflow. |
| `machine-learning` | [Data and ML](stacks/data-ml.md) covers promotion evidence for production model changes. Framework-specific and recommender workflows remain upstream. |
| `rules-core`, `agents-core`, `commands-core`, `hooks-runtime`, `platform-configs` | The [Engineering runtime packages](stacks/engineering.md#optional-runtime-packages) cover project handoffs, delivery planning, build diagnostics, browser testing and public documentation lookup. Consult the [harness verification record](stacks/engineering.md#verification) for the tested deployment paths. |
| `security` | [Change Review](../.apm/skills/change-review/SKILL.md) covers defensive review of an existing change. Exploit-hunting automation is outside the integration scope. |
| `skill-unified-memory`, `orchestration` | No ECC runtime port. Use [Session Handoff](../.apm/skills/handoff/SKILL.md) for a project-owned note and [Parallel Stage Orchestration](../.apm/skills/parallel-stage-orchestration/SKILL.md) for existing EE delegation guidance. |
| `research-apis`, `business-content`, `operator-workflows`, `operator-desk-patterns` | Upstream modules. Documentation Lookup covers public technical documentation and the existing [Jira BDD Delivery Stack](stacks/jira-bdd.md) covers ticket-driven delivery. |
| `prediction-market-skills`, `ito-compute`, `nasiko-control-plane` | Vendor and domain workflows remain upstream. |
| `social-distribution`, `media-generation`, `swift-apple`, `supply-chain-domain`, `document-processing` | These domain modules remain upstream. |
| `docs-ja-jp`, `docs-zh-cn`, `docs-ko-kr`, `docs-pt-br`, `docs-ru`, `docs-tr`, `docs-vi-vn`, `docs-zh-tw`, `docs-de-de`, `docs-uk-ua`, `docs-pl` | Localised reference sets remain upstream. |

For a new adaptation, check the existing EE catalogue for the same workflow and review the pinned upstream files and dependencies. Keep worked scenarios and attribution with the skill. Verify installation in a disposable consuming project and record any native or service-dependent checks separately. Runtime packages require evidence from their intended harness before making support claims.

## Enterprise pack verification

APM 0.39.1 registered a local snapshot of the complete marketplace and installed the four enterprise packs in disposable Linux Git projects. Claude Code, Codex, Copilot, Cursor, Gemini CLI, Antigravity, OpenCode, Hermes, Kiro and experimental OpenClaw each received all 12 skills with their references and licence notices. Frozen installs and `apm audit` passed for every target. OpenCode 1.19.6 discovered all 12 skills, and a Chromium check confirmed the catalogue generated the expected commands for each pack and their combined selection. Native task outcomes and integrations with live enterprise systems remain unverified for these packs.
