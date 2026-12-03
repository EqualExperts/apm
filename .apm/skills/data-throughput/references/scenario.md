# Data Throughput scenario

A synthetic landing pipeline appears fast but cannot catch up. The transform stage keeps rescanning complete partitions. Use a checkpoint for one test partition and verify identical keys and counts under a replay before comparing freshness and total work.

Record stage timings, input and output counts, checkpoint behaviour and projected time to clear the backlog.
