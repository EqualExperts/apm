# ECC Delivery Assurance Pack

Understand unfamiliar repositories, maintain canonical documentation and record release evidence. This experimental pack contains independently installable guidance maintained by the Equal Experts APM maintainers.

| Skill | When to use it |
| --- | --- |
| [Codebase Onboarding](../../.apm/skills/ecc-codebase-onboarding/SKILL.md) | Map an unfamiliar repository when joining a project, investigating a new subsystem or locating its build, test and delivery entry points. |
| [Documentation Governance](../../.apm/skills/ecc-docs-governance/SKILL.md) | Reconcile project documentation when multiple sources describe the same decisions, ownership, current status or operating procedures. |
| [Delivery Evidence](../../.apm/skills/ecc-delivery-evidence/SKILL.md) | Review handoff or release evidence when a change has required checks, unresolved blockers or automated gates that need a clear disposition. |

Select the pack in the catalogue or [register a pinned EE marketplace revision](ecc-engineering.md) and install the skills together. Choose the target used by the consuming project.

```shell
apm install ecc-codebase-onboarding@equal-experts-apm ecc-docs-governance@equal-experts-apm ecc-delivery-evidence@equal-experts-apm --target codex
```

Each skill links to its own upstream source and includes the MIT notice. The pack uses project-owned tools and carries no executable dependencies.
