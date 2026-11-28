---
name: ecc-llm-cost-controls
description: Review an LLM pipeline when choosing model routes, retry budgets, cache policy or cost limits while preserving task quality.
---

# LLM Cost Controls

1. Measure token consumption, latency, task success and total spend per route. Include retries, fallback calls and cache misses. Use the project’s actual billing rates.
2. Define eligibility for lower-cost routes and escalation based on observable task requirements and evaluation results. Validate responses before retrying or escalating.
3. Set a budget per task and batch. On exhaustion, record the remaining work and stop or use an approved lower-cost path. Scope cache keys to the input, model, prompt version and applicable data boundary.
4. Compare routing changes against fixed quality and latency gates. Report spend per successful task and identify the routes or retry classes that explain the difference.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
