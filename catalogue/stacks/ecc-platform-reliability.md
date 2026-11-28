# ECC Platform Reliability Pack

Review Kubernetes workloads, observe canaries and verify performance improvements. This experimental pack contains independently installable guidance maintained by the Equal Experts APM maintainers.

| Skill | When to use it |
| --- | --- |
| [Canary Watch](../../.apm/skills/ecc-canary-watch/SKILL.md) | Observe a software canary when checking known service signals during a rollout or verifying a fix against a stable control. |
| [Kubernetes Workload Review](../../.apm/skills/ecc-kubernetes-workload-review/SKILL.md) | Review Kubernetes workload manifests or rendered templates when changing probes, resources, rollout behaviour or workload identity. |
| [Performance Benchmarking](../../.apm/skills/ecc-performance-benchmarking/SKILL.md) | Compare a performance change against a reproducible baseline when optimising throughput, latency, resource use or cost. |

Select the pack in the catalogue or [register a pinned EE marketplace revision](ecc-engineering.md) and install the skills together. Choose the target used by the consuming project.

```shell
apm install ecc-canary-watch@equal-experts-apm ecc-kubernetes-workload-review@equal-experts-apm ecc-performance-benchmarking@equal-experts-apm --target codex
```

Each skill links to its own upstream source and includes the MIT notice. The pack uses project-owned tools and carries no executable dependencies.
