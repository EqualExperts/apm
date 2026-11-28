# Worked architecture decision record

## Adopt a managed queue for email delivery

**Status** Proposed

### Context

The API sends email synchronously. An email provider outage can delay order confirmation. The team already operates a managed broker and requires delivery attempts to survive API restarts.

### Options and trade-offs

| Option | Benefit | Consequence |
| --- | --- | --- |
| Keep synchronous delivery | One execution path | API latency and delivery availability remain coupled |
| Use the existing managed queue | Separates delivery from the API and supports retries | Requires worker operations, monitoring and duplicate handling |
| Add a second broker | Allows a dedicated policy | Adds another service to operate |

### Proposed decision

Use the existing queue. Define the enqueue point and a stable message identifier before rollout. Track age of the oldest pending message and duplicate delivery in the rehearsal. Revisit the decision if the broker cannot meet the retention requirement.

### Consequences

API responses can return before email is sent. Operators need a retry and dead-letter handling procedure. If the team accepts this decision and it supersedes a previous one, link the two records so readers can follow the change in rationale.
