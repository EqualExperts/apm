---
name: ecc-e2e-testing
description: Design or review browser end-to-end tests when validating a critical user journey across the UI and service boundaries, stabilizing selectors, or diagnosing flaky tests.
---

# End-to-End Testing

1. Identify the user-visible behaviour and select a critical journey suitable for the project’s existing test runner. Make data unique per run and avoid dependencies on test order.
2. Prefer user-facing roles and labels, observable state and retryable assertions over timing assumptions. Use owned fixtures and keep environment-dependent services explicit.
3. Verify the success path and a material failure or recovery path. Capture a useful trace for failures and report the browsers and conditions exercised.

Use the [worked scenario](references/scenario.md) for a representative application. See [provenance and scope](references/provenance.md) for the upstream source and requirements.
