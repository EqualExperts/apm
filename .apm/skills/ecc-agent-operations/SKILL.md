---
name: ecc-agent-operations
description: Define or review operating controls for a deployed agent when setting access boundaries, runtime limits, ownership or incident recovery.
---

# Agent Operations

1. Map the workload, operator, environments, permitted tools and data access. Identify what a run can change and where a human can stop it.
2. Specify lifecycle controls, including an owner, a pause mechanism, bounded retries and timeouts, and a procedure to recover interrupted work. Verify how each control behaves under failure.
3. Track successful tasks, failure classes, retry rates, recovery time and cost per successful task. Record workflow and model revisions without storing raw sensitive prompts or tool output.
4. During an incident, pause the affected route, preserve approved evidence and test the smallest correction against representative failures. Resume gradually after the owner reviews the evidence.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
