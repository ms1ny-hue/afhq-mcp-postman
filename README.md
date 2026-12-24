# Agentic Finance HQ public MCP API collection

Explore a real public Model Context Protocol (MCP) server from Postman or a coding agent. Discover reusable skills and runnable project starters without a private account, executing an agent or purchasing anything.

- [Agent Skills and MCP](https://agenticfinancehq.com/resources/agent-skills)
- [Build Studio](https://agenticfinancehq.com/resources/build-studio)
- [MCP specification: Streamable HTTP](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)

## Run in Postman

[Open the public Postman API Network collection](https://www.postman.com/michael-stanat-7829181/agentic-finance-hq-public-developer-apis/collection/d7j9tcy/agentic-finance-hq-public-mcp-api). The server is also [listed in the official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.ms1ny-hue%2Fafhq-agent-skills/versions/1.0.0).

1. Download `afhq-public-mcp.postman_collection.json` and import it as a collection in Postman.
2. Leave the collection variable `mcp_endpoint` at the public HTTPS endpoint.
3. Run **Initialize** and **List available tools**. The requests use JSON-RPC and accept either JSON or server-sent events (SSE).
4. Run the six example requests separately or through Collection Runner. Inspect the `result.content` array and the response tests.

The server is stateless; no session ID, token, cookies or credentials are supplied by this collection. These are request examples for public resources, not a general implementation of the MCP protocol or authorization flow. A full MCP client should follow the negotiated protocol and its lifecycle. The API does not create a transaction, modify state, or expose member-only skill files.

## Examples

| Business problem | Request |
|---|---|
| Prevent duplicate bookings for a clinic, studio or workshop | `search_project_kits` and `get_project_kit` |
| Turn a feature requirement into an implementation brief | `get_free_skill` |
| Find application ideas across industries | `find_applications` |
| Inspect a webhook skill before downloading or adopting it | `search_skills` and `get_skill_metadata` |

The examples return public learning resources and illustrative application ideas; they do not establish customer demand or production readiness. Follow the linked project requirements before deploying.

## Reproduce the smoke check

With Python 3, curl and internet access:

```sh
python3 verify.py
```

The script checks HTTP status through curl, JSON-RPC IDs, server identity, all six public read-only tool annotations and each tool's returned content. All eight requests passed against the live public server on December 24, 2026. The public collection was also imported and run in Postman on December 24, 2026: eight requests, 40 passing checks and zero errors. Requests made using Python's default urllib client returned HTTP 403; use the supported MCP client or the demonstrated curl path.

The collection and verification script are independently authored by Agentic Finance HQ. This is not an official Postman or Stripe product.
