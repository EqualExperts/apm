---
name: ecc-redis-workload-review
description: Review Redis usage when changing caching, counters or streams and checking expiration, eviction, atomicity or recovery.
---

# Redis Workload Review

1. Identify the authoritative data source and the failure consequence of evicted, expired or unavailable keys. Choose a structure and key scope around access patterns.
2. Define TTL and freshness expectations, invalidation and negative-cache behaviour. Check connection pool limits, timeouts and response to retries or Redis unavailability.
3. Review atomicity for multi-step updates and retries. Validate cluster key placement and failover semantics when the project relies on them.
4. Test representative misses, expiry, concurrent requests and outages in a disposable environment. Record any behaviour that depends on deployed Redis topology or client configuration.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
