---
name: ecc-ml-promotion
description: Plan or review a production ML model change when improving offline metrics, setting promotion gates or designing monitoring and rollback.
---

# ML Model Promotion

1. Identify the decision the system makes, the baseline, the data and model artefacts, and the cost of mistakes. Define metrics and slices from the project’s intended use.
2. Validate data contracts, split strategy and feature timing. Pin dataset and model revisions, check for leakage and compare against the baseline under equivalent conditions.
3. Specify promotion gates for quality, latency, reliability and cost as relevant. Confirm how delayed outcomes, missing labels and drift will be detected and who reviews them.
4. Define rollback and verify compatibility with serving and data contracts. Report measured results, unresolved risks and release disposition using evidence from the intended evaluation environment.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
