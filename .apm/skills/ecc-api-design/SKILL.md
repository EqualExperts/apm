---
name: ecc-api-design
description: Design or review REST API contracts for new or existing endpoints. Use when choosing resource URLs, HTTP methods and status codes, pagination, filtering, error responses, rate limits, versioning, or a client-compatible rollout.
---

# REST API design

1. Identify the consumers, their use cases and the resource lifecycle. Read the existing routes, API contract, client expectations and naming conventions. Establish which behaviours are already relied on before proposing changes.
2. Define the resource URLs, supported methods and request schemas. Specify success statuses, headers, payloads, and which operations clients can retry safely. Define authentication and resource-level authorization as part of the contract. Keep internal details and sensitive data out of responses and examples.
3. For collections, bound page size and allowed filters and sort fields. Decide whether callers need page numbers or forward traversal. Define a stable order with a unique tie-breaker and document what happens when records change between requests. Preserve the query across page links and test pagination within the caller's authorized scope.
4. Reuse the API's error format. Specify client-visible outcomes for invalid input, authorization, missing resources, conflicts and enforced rate limits. Document how callers recover, including retry timing when available.
5. Classify changes against real consumers and generated clients. Keep existing clients working through additive changes where their contracts permit, or plan a versioned transition with a migration path and retirement criteria.
6. Deliver the proposed or reviewed contract, explicit assumptions, and the tests and rollout needed. Use the project's existing contract format and check both successful and unsuccessful requests. Distinguish checks run from checks still needed.

Use [REST contract examples](references/rest-contracts.md) when choosing pagination, errors or compatibility test cases. See [provenance and scope](references/provenance.md) for the upstream revision and package requirements.
