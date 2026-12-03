---
name: ecc-change-review
description: Review an existing change for correctness, regressions, data handling, authorization mistakes and missing verification before merge.
---

# Change Review

1. Read the requested behaviour and applicable project rules. Identify the changed entry points and trace their effects on existing callers and persisted data.
2. Check failure paths, permission checks, upgrade compatibility, error handling and concurrency where relevant. Explain the changed behaviour and fix for each finding using repository evidence.
3. Prioritize actionable findings by impact and identify the relevant location. Record tested paths and any remaining uncertainty. Keep proposed remediation within the change’s intent.

Use the [worked scenario](references/scenario.md) for a representative application. See [provenance and scope](references/provenance.md) for the upstream source and requirements.
