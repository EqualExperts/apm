# REST contract examples

## Listing orders

Suppose customers need to browse their recent orders and filter by status. Define a bounded page size, an explicit list of supported statuses and a stable order by `createdAt DESC, id DESC`. Keep the sort keys immutable for this traversal. Apply authorization and filters before pagination. A cursor should be opaque to clients, bound to the filter and sort, and validated on receipt. Recheck authorization on every page.

```http
GET /orders?status=open&limit=20
```

A successful response can carry the next link in the established collection envelope.

```json
{
  "data": [{"id": "order-123", "status": "open", "createdAt": "2026-01-01T08:00:00Z"}],
  "links": {"next": "/orders?status=open&limit=20&cursor=example-cursor"}
}
```

Use the final returned sort key as the next-page boundary. Document when the next link is absent and how inserts, deletions and filter changes affect traversal. This approach provides a stable ordering; snapshot consistency needs its own contract and implementation. Offset pagination can suit a bounded dataset where callers need direct access by page number.

## Reporting invalid input

For an API that uses HTTP Problem Details, document a stable problem type and return a status consistent with the response. Keep the same error contract across endpoints.

```http
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json

{
  "type": "https://api.example.com/problems/invalid-filter",
  "title": "Invalid filter",
  "status": 400,
  "detail": "The status filter must be open or closed."
}
```

For requests throttled by a rate limiter, document the quota scope, the response status and any retry delay the service provides. Use the same resource-authorization policy for single-item and collection endpoints, including later pages.

## Checking compatibility

Send a first-page request, follow the returned next link, and include several rows with identical primary sort keys. Check the page-size cap, invalid filters and cursors, empty collections, and that a caller sees only their own records. If adding a field, exercise a representative existing client, including strict decoders. Changing a field type, meaningful default or existing error status can require a transition even when the URL stays the same.

Consult [HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) for method and status semantics and [Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457) for the example error format.
