---
name: ecc-deployment-patterns
description: Plan or review a software rollout when choosing a release sequence, readiness checks, health thresholds, canaries, or rollback and recovery steps.
---

# Deployment Patterns

1. Identify delivery constraints, active versions, dependencies and existing release procedures. Establish the expected baseline and a named source of evidence.
2. Choose a rollout sequence and define metrics, thresholds, an observation interval and criteria for proceeding, pausing or reversing. Coordinate database and API compatibility with the rollout.
3. Exercise the change with representative traffic or a synthetic probe. Record the rollback procedure, including steps needed if state has changed, and separate observations from proposed checks.

Use the [worked scenario](references/scenario.md) for a representative application. See [provenance and scope](references/provenance.md) for the upstream source and requirements.
