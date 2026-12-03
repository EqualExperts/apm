---
name: ecc-data-throughput
description: Diagnose lag or low throughput in a data pipeline when extraction, transfer, loading or transformation might be limiting freshness.
---

# Data Throughput

1. Measure the incoming rate, backlog and freshness at each boundary. Distinguish completed data from live arrivals and record where retries and duplicate work occur.
2. Choose a bounded experiment for the measured bottleneck. Consider data locality, batch size, partition layout or staging only where the measurements point.
3. Preserve idempotency, restartability and reconciliation when changing checkpoints or writes. Verify key counts, timestamps and duplicates under retries and late arrivals.
4. Report end-to-end freshness and resource use along with stage timing. Check whether the processing rate can sustainably exceed new arrivals.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
