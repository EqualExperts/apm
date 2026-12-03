---
name: ecc-kubernetes-workload-review
description: Review Kubernetes workload manifests or rendered templates when changing probes, resources, rollout behaviour or workload identity.
---

# Kubernetes Workload Review

1. Inspect the rendered resources and target API versions. Check selectors, service ports, workload identity and namespace scope against the intended deployment.
2. Evaluate startup, readiness and liveness against real lifecycle behaviour. Check resource requests, limits and autoscaling assumptions against measured workload behaviour.
3. Review rollout capacity, disruption settings, secret references and service account permissions. Check whether rollback can restore service and remain compatible with changed state.
4. Use local rendering and schema checks where available, then report cluster-dependent checks separately. Run cluster validation only in the explicitly authorised environment.

Use the [worked scenario](references/scenario.md) when applying the workflow. See [provenance and scope](references/provenance.md) for its source and prerequisites.
