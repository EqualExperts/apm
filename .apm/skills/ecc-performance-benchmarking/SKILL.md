---
name: ecc-performance-benchmarking
description: Compare a performance change against a reproducible baseline when optimising throughput, latency, resource use or cost.
---

# Performance Benchmarking

1. Choose a workload, correctness oracle, target metric and budget for variants. Record hardware, software versions, data shape and which setup work is timed.
2. Measure the baseline repeatedly under comparable conditions. Separate cold-start and steady-state measurements when relevant.
3. Test one attributable change per variant. Reject results that weaken the correctness contract, invalidate comparability or exceed the agreed resource budget.
4. Repeat the baseline and candidate to confirm the improvement. Report distributions, variance, sample count and cases where the change regresses.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
