---
name: ecc-database-migrations
description: Plan, implement or review database schema and data migrations. Use when changing columns, constraints or indexes, backfilling records, or coordinating a staged rollout with live application versions, data checks and a recovery plan.
---

# Database migrations

1. Identify the database engine and version, migration runner, table size, write traffic and every active reader and writer. Inspect the schema and migration history. Confirm the requested environment and authority before connecting to shared systems or applying changes.
2. Design schema expansion so existing application versions keep working. Check engine-specific lock modes, table rewrites, transaction boundaries, and the runner's failure and retry behaviour. Preserve applied migration files and add new migrations for subsequent changes.
3. For changes that span deployments, plan the compatibility releases and writer cutover before starting a backfill. Define the source of truth and ensure concurrent writes cannot be replaced by stale backfill work. Separate long-running data work from schema changes where that improves recovery or limits lock duration.
4. Make the backfill resumable with bounded transactions, a retry-safe update and a way to measure remaining work. Define reconciliation checks and operational thresholds for pausing. Rehearse with representative synthetic or otherwise authorized data in an isolated environment.
5. Validate parity and constraints before switching reads. Keep older application versions compatible for the agreed rollback window. Contract the old schema in a later migration after confirming every reader and writer has moved, and document recovery if contraction loses data.
6. Report the migration and deployment order, verification evidence, and how to pause, resume and recover at each stage. Identify any phase that still needs operator action or review before execution.

Read the [PostgreSQL expand–contract example](references/postgresql-expand-contract.md) for a staged column replacement and engine-specific DDL considerations. See [provenance and scope](references/provenance.md) for package requirements.
