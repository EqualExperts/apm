---
name: ecc-agent-evaluation
description: Design or review agent evaluations when changing a prompt, model, skill, tooling or permission boundary and comparing behaviour across versions.
---

# Agent Evaluation

1. Write representative cases and acceptance criteria first. Cover capability, regression and failure paths, including ambiguous input and unavailable tools.
2. Use deterministic checks for assertions about files, commands and decisions. Document the rubric and sampling process for qualitative checks. Measure evaluator disagreement before treating a judge score as a release gate.
3. Run the same fixtures against the baseline and candidate with equivalent budgets and tool access. Record revisions, run counts, case-level outcomes, latency and cost where relevant.
4. Distinguish first-attempt success, at least one success in repeated trials, and consistent success across trials. Set promotion and rollback gates before examining the candidate results.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
