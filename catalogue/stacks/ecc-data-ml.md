# ECC Data and ML Pack

Improve data throughput, review Redis behaviour and promote production models with evidence. This experimental pack contains independently installable guidance maintained by the Equal Experts APM maintainers.

| Skill | When to use it |
| --- | --- |
| [Data Throughput](../../.apm/skills/ecc-data-throughput/SKILL.md) | Diagnose lag or low throughput in a data pipeline when extraction, transfer, loading or transformation might be limiting freshness. |
| [Redis Workload Review](../../.apm/skills/ecc-redis-workload-review/SKILL.md) | Review Redis usage when changing caching, counters or streams and checking expiration, eviction, atomicity or recovery. |
| [ML Model Promotion](../../.apm/skills/ecc-ml-promotion/SKILL.md) | Plan or review a production ML model change when improving offline metrics, setting promotion gates or designing monitoring and rollback. |

Select the pack in the catalogue or [register a pinned EE marketplace revision](ecc-engineering.md) and install the skills together. Choose the target used by the consuming project.

```shell
apm install ecc-data-throughput@equal-experts-apm ecc-redis-workload-review@equal-experts-apm ecc-ml-promotion@equal-experts-apm --target codex
```

Each skill links to its own upstream source and includes the MIT notice. The pack uses project-owned tools and carries no executable dependencies.
