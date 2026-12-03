---
name: ecc-postgres-patterns
description: Review PostgreSQL query behaviour, schema and indexing when diagnosing slow queries, evaluating a proposed index, or checking query and authorization assumptions.
---

# PostgreSQL Query Design

1. Identify the PostgreSQL version, query parameters, workload distribution and table statistics. Use the project’s approved diagnostic environment.
2. Read the plan and compare estimates with representative observations when execution is appropriate. Identify the largest cost contributors, then consider query, index and schema changes against actual use.
3. Compare read improvements with storage, write overhead and rollout risks. Verify applicable row access rules and document how to observe performance after a change.

Use the [worked scenario](references/scenario.md) for a representative application. See [provenance and scope](references/provenance.md) for the upstream source and requirements.
