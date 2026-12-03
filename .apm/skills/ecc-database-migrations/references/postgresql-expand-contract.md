# PostgreSQL expand–contract example

Suppose an application replaces a non-null `accounts.username` column with `display_name`, with identical values during the transition. Start with the old column as the source of truth. The SQL below illustrates the database steps. Test the application changes and deployment ordering as part of the migration.

| Stage | Change | Evidence before proceeding |
| --- | --- | --- |
| Expand | Add a nullable `display_name` with a separate schema migration. Keep readers on `username`. | The old application still reads and writes successfully. Lock wait and transaction duration stay within the rehearsal thresholds. |
| Update writers | Deploy code that writes the same value to both columns in one transaction. Include workers, import jobs and other writers. | All old-only writers have drained. Both insert and update paths maintain parity. |
| Backfill | Copy the current source value in bounded transactions. Resume from recorded progress or rerun completed ranges safely. | An interrupted batch can be retried, concurrent writes remain consistent, and reconciliation finds zero mismatches. |
| Switch reads | Deploy code that reads `display_name` and continues writing both values. Use the new read path while observing the rollback window. | New reads and writes pass, parity holds, and the pre-switch dual-writing release can still be restored. |
| Contract | Remove old-column references and handle legacy constraints so new-only writes can succeed. Drain remaining dual writers before dropping `username` in a later migration. | All consumers use the new schema, the rollback window has closed, and recovery from the destructive change has been rehearsed. |

## Expand and backfill

```sql
ALTER TABLE accounts ADD COLUMN display_name text;
```

Even a metadata-only change can take a table lock. Rehearse lock timing and choose timeouts in line with the migration runner's transaction boundaries. Check defaults and constraints separately for rewrites or validation scans.

With a stable indexed primary key, issue one update per bounded ID range and commit that range before recording progress. The runner supplies `:start_id` and `:end_id` using its parameter syntax. This example uses the old column's current value and matches only rows that differ.

```sql
UPDATE accounts
SET display_name = username
WHERE id >= :start_id AND id < :end_id
  AND display_name IS DISTINCT FROM username;
```

Start only after the atomic dual writers have replaced the old writers. Exercise both update orders between writers and the backfill in the application's isolation level and verify its retry handling. Track throughput and replication lag alongside application latency and lock waits. Reconcile over the whole population, using bounded reads if a full scan would affect service.

```sql
SELECT count(*) AS mismatches
FROM accounts
WHERE display_name IS DISTINCT FROM username;
```

## Contract and recover

Add and validate equivalent constraints and indexes on the new column before retiring the old ones. Account for uniqueness, foreign keys, views and triggers. If using `CREATE INDEX CONCURRENTLY` on a supported table, configure the runner for execution outside a transaction block and check for invalid indexes after a failed attempt.

Before dropping `username`, verify that the contract release can insert rows despite the legacy `NOT NULL` requirement. Plan any relaxation of that requirement as a separate step after the rollback window. Up to read cutover, a failed backfill can pause with reads on the old column. During dual writes, reverting the read path preserves compatibility. Once new-only writes begin or the old column is dropped, restoring the previous application may require a repair migration or data recovery. Record the recovery method before contracting.

Check the documentation for the deployed PostgreSQL version, especially [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) and [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html).
