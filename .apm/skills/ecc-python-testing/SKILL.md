---
name: ecc-python-testing
description: Design or review pytest tests when covering a Python behaviour, parameterizing cases, building fixtures, checking exceptions, or isolating dependencies.
---

# Python Testing

1. Read the Python project's existing test layout, runner and dependency conventions. Define the observable behaviour, representative boundaries and expected failure cases.
2. Use parameterization when cases share the same behaviour and assertions. Prefer explicit, local fixtures with cleanup and choose the smallest scope that preserves isolation.
3. Exercise real code at the boundary the test is intended to validate. Substitute external collaborators where isolation is needed and check effects that matter to clients. Keep time, random values and external services deterministic where possible.
4. Run a focused check before the broader suite when the project supports it. Use the team's coverage expectations and report commands, results and remaining gaps.

Use the [worked reference](references/pytest-cases.md) for a representative task and review checks. See [provenance and scope](references/provenance.md) for the source revision and requirements.
