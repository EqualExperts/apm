---
name: ecc-canary-watch
description: Observe a software canary when checking known service signals during a rollout or verifying a fix against a stable control.
---

# Canary Watch

1. Confirm the approved environment, release identifiers, baseline, canary cohort and watch window. Define the signal owner and the conditions for continuation, pause and rollback.
2. Use existing dashboards and approved synthetic read-only checks. Compare canary and control over equivalent windows and track sample sizes, request failures and latency.
3. Distinguish missing telemetry, transient noise and sustained threshold breach. Keep polling bounded and stop on expiry or when the agreed failure condition is reached.
4. Report the signal history and the resulting rollout recommendation. Apply traffic, deployment or notification changes only when requested and authorised.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
