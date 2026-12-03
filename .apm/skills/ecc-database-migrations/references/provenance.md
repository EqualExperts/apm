# Provenance and scope

Adapted from [ECC Database Migrations](https://github.com/affaan-m/ECC/blob/c05b2d6614f62f6db0047669aa4eefb223d478f9/skills/database-migrations/SKILL.md) in release `v2.2.3`, commit `c05b2d6614f62f6db0047669aa4eefb223d478f9`. Copyright Affaan Mustafa. The [upstream MIT notice](../LICENSE.txt) is included in this package.

The Equal Experts APM maintainers maintain this experimental adaptation. It condenses the workflow, adds a writer cutover before backfill, and makes lock, recovery and migration-runner behaviour explicit. The package contains instructions and references. The workflow uses the consuming project's approved database and migration tooling. The worked example is for PostgreSQL and requires checking the installed engine version and runner behaviour.
