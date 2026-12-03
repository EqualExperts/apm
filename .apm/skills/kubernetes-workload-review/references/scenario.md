# Kubernetes Workload Review scenario

A web Deployment changes readiness and resource limits. Confirm readiness measures traffic-serving capability and that slow startup does not cause premature liveness restarts. Verify the resource settings in a test namespace under representative load before recommending promotion.

Record each accepted and outstanding check against the rendered revision. See the [Kubernetes workload documentation](https://kubernetes.io/docs/concepts/workloads/).
