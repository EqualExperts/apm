# Redis Workload Review scenario

A read-through product cache adds a TTL. Verify the database remains authoritative, cache misses repopulate the value, and Redis timeouts degrade to a bounded fallback. Use fixture keys to exercise expiration and concurrent cache misses.

Record the durability requirement, key scope, TTL, failure behaviour and the authority for each data path. See the [Redis documentation](https://redis.io/docs/latest/).
