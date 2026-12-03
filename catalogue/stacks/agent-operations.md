# Agent Operations Pack

Operate agent workloads with measurable reliability, promotion criteria and cost limits. This experimental pack contains independently installable guidance maintained by the Equal Experts APM maintainers.

| Skill | When to use it |
| --- | --- |
| [Agent Operations](../../.apm/skills/agent-operations/SKILL.md) | Define or review operating controls for a deployed agent when setting access boundaries, runtime limits, ownership or incident recovery. |
| [Agent Evaluation](../../.apm/skills/agent-evaluation/SKILL.md) | Design or review agent evaluations when changing a prompt, model, skill, tooling or permission boundary and comparing behaviour across versions. |
| [LLM Cost Controls](../../.apm/skills/llm-cost-controls/SKILL.md) | Review an LLM pipeline when choosing model routes, retry budgets, cache policy or cost limits while preserving task quality. |

Select the pack in the catalogue or [register a pinned EE marketplace revision](engineering.md) and install the skills together. Choose the target used by the consuming project.

```shell
apm install agent-operations@equal-experts-apm agent-evaluation@equal-experts-apm llm-cost-controls@equal-experts-apm --target codex
```

Each skill links to its own upstream source and includes the MIT notice. The pack uses project-owned tools and carries no executable dependencies.
