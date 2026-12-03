# ECC Docs MCP

Experimental [Context7](https://github.com/upstash/context7) integration for public library documentation lookup. It adapts the entry in the [ECC v2.2.3 MCP template](https://github.com/affaan-m/ECC/blob/c05b2d6614f62f6db0047669aa4eefb223d478f9/mcp-configs/mcp-servers.json) with an explicit package version and a distinct server name. The upstream MIT notice accompanies the package.

Register the [pinned EE marketplace](../../../catalogue/stacks/ecc-engineering.md) and install with `apm install ecc-docs-mcp@equal-experts-apm --target codex`, selecting your harness target. Requires Node.js 20.18.1 or later and npm registry access on the first launch. The server sends documentation queries to Context7. Use public library names and questions without credentials, source code or client data. If your project requires an API key, configure it through the harness's approved secret mechanism.

Use `apm mcp list` to inspect the configuration and the harness's MCP controls to enable or disable the server. The Equal Experts APM maintainers maintain this configuration.
