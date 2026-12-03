---
name: ecc-docker-patterns
description: Design or review Dockerfiles and Compose configurations when changing container builds, local development services, image runtime configuration, ports, volumes, or service readiness.
---

# Docker Patterns

1. Identify the intended development or delivery environment, supported architectures, and how the project builds, tags and runs images.
2. Review the build inputs and cache boundaries. Use a suitable base image and reproducible dependency inputs. Keep secrets out of image layers and build context. Separate build-time and runtime dependencies where appropriate.
3. Review runtime identity, permissions, writable paths, volume ownership and network exposure for each service. Keep dependencies internal when only other services need them. Document where credentials and configuration come from.
4. Check service readiness, failure and recovery behaviour. Use existing build and smoke-test commands where available, and report the tested engine, architecture and environment.

Use the [worked reference](references/compose-review.md) for a representative task and review checks. See [provenance and scope](references/provenance.md) for the source revision and requirements.
