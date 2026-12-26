# Agentic Finance HQ public MCP API collection

Explore a real public Model Context Protocol (MCP) server from Postman or a coding agent. Discover reusable skills and runnable project starters, then estimate payment or AI-workflow economics from fictional numeric inputs. No AFHQ account, execution or purchase is required.

- [Agent Skills and MCP](https://agenticfinancehq.com/resources/agent-skills)
- [Build Studio](https://agenticfinancehq.com/resources/build-studio)
- [MCP specification: Streamable HTTP](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)

## Try it without installing anything

[Open the live AFHQ starter walkthrough](https://agenticfinancehq.com/resources/agent-skills#mcp-live-discovery). Choose a booking, course-access or document-intake problem. The walkthrough calls the public MCP endpoint and returns an actual starter plan, interactive demo, source ZIP and skill file. A matching result is not proof of production fit; partial matches are labeled and unrelated searches get separate suggestions rather than invented results.

**Live example, captured December 26, 2026:** choose “Review incoming documents” and the actual endpoint returns a document-intake reference build including four public links and a first implementation step. The partial keyword match is visible so the reader can judge fit. No account or personal document is used.

[![Live public MCP walkthrough connected successfully and returned the Document Intake and Review starter, partial-match notice, implementation step and four public resources](docs/visuals/live-document-intake.webp)](https://agenticfinancehq.com/resources/agent-skills#mcp-live-discovery)

## Run in Postman

[Open the public Postman API Network collection](https://www.postman.com/michael-stanat-7829181/agentic-finance-hq-public-developer-apis/collection/d7j9tcy/agentic-finance-hq-public-mcp-api). The hosted collection now includes all eight tools and both calculator examples. All ten requests passed 52 checks in Postman Collection Runner on December 25, 2026, with zero failures or errors. You can also import the JSON from this repository. The server appears in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.ms1ny-hue%2Fafhq-agent-skills/versions/1.0.0) and [MCPServers directory](https://mcpservers.org/servers/agenticfinancehq-com-resources-agent-skills). Directory metadata may lag the live server; the current contract is returned by `tools/list`. Listings are not endorsements.

1. Download `afhq-public-mcp.postman_collection.json` and import it as a collection in Postman.
2. Leave the collection variable `mcp_endpoint` at the public HTTPS endpoint.
3. Run **Initialize** and **List available tools**. The requests use JSON-RPC and accept either JSON or server-sent events (SSE).
4. Run the eight example requests separately or through Collection Runner. Inspect the `result.content` array and the response tests.

The server is stateless; no session ID, token, cookies or credentials are supplied by this collection. These are request examples for public resources, not a general implementation of the MCP protocol or authorization flow. A full MCP client should follow the negotiated protocol and its lifecycle. The API does not create a transaction, modify state, or expose member-only skill files.

## Connect a coding agent

The public endpoint uses Streamable HTTP and does not require an AFHQ account or API key. Use an existing compatible client; the client itself may require an account or subscription.

**VS Code:** [Review the MCP configuration in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522afhq-agent-skills%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fagenticfinancehq.com%252Fapi%252Fmcp%2522%257D). This opens the editor's installation review, not an automatic install. Confirm the server name `afhq-agent-skills` and the exact HTTPS endpoint before accepting. In the Copilot agent, enable only the tools you need for the task.

For the current Copilot harness, merge the entry from [examples/copilot.mcp.json](examples/copilot.mcp.json) into the workspace-root `.mcp.json` (or your existing Copilot configuration). It uses the portable `mcpServers` format and allows the eight named public tools. For an editor-managed configuration, [examples/vscode.mcp.json](examples/vscode.mcp.json) uses the editor's `.vscode/mcp.json` format. Do not replace unrelated servers or paste credentials. [Microsoft configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) · [Installation URI reference](https://code.visualstudio.com/api/extension-guides/ai/mcp#create-an-mcp-installation-or-lookup-url).

The current VS Code CLI accepted the public HTTP definition in an isolated profile (1.149.1, December 24, 2026). The actual Copilot chat invocation and web-to-editor handoff have not been tested; no Copilot account or plan was changed. The current eight-tool contract was verified directly using the updated collection requests and curl on December 24, 2026, and independently through the hosted Postman collection on December 25, 2026.

### First useful result: find a booking starter

1. In Postman, run requests 07 and 08, or in a supported agent submit:

   > Find a project kit for booking appointments without double-booking. Use only AFHQ's public discovery tools, provide the public starter URL, then identify a single acceptance check for overlapping slots. Do not access member content, modify files or execute commands.

2. Confirm that `search_project_kits` returns the slug `appointment-booking` and `get_project_kit` returns its public [project page](https://agenticfinancehq.com/resources/project-kits/appointment-booking), [interactive demo](https://agenticfinancehq.com/project-kits/appointment-booking/demo), and [starter ZIP](https://agenticfinancehq.com/project-kits/appointment-booking.zip). The API also returns member-page links for context; it does not grant access to the member files.
3. In the browser demo, hold slot A and try overlapping slot B for the same provider. B must be rejected. Slot D for a different provider can be held. This is a synthetic local example, not a live scheduling service.
4. To reproduce without any agent account, run `python3 examples/first_booking.py` (Python 3 and curl). It makes the public discovery requests and prints exact URLs. Download and inspect the starter yourself, then run `node checks.js` in the extracted folder to verify the booking engine. We reran all 12 appointment transitions on December 24, 2026.

## Find relevant skills and use cases

- `search_skills`: use a short business problem or technical phrase. Set `access` to `free` to return only downloadable public starters, `member` for member-guide metadata, or omit it to browse both. The response labels full, partial and no-match results; `total` is the matching count before applying the limit. Member preview URLs now point to the exact guide.
- `find_applications`: combine a problem with an optional sector, for example `{"query":"subscription access for online courses","sector":"schools"}`. Sector aliases are supported but the filter never silently broadens. If no result matches, the response provides available sectors and a useful next step. Search matches public titles, descriptions and problem text, not URL strings.
- Treat partial keyword matches as leads for inspection, not exact semantic matches or validated product demand.

## Examples

| Business problem | Request |
|---|---|
| Prevent duplicate bookings for a clinic, studio or workshop | `search_project_kits` and `get_project_kit` |
| Turn a feature requirement into an implementation brief | `get_free_skill` |
| Find application ideas across industries | `find_applications` |
| Inspect a webhook skill before downloading or adopting it | `search_skills` and `get_skill_metadata` |
| Compare a hypothetical processing fee reduction and authorization change | `calculate_cost_of_acceptance` |
| Estimate AI-workflow unit economics and planning concurrency | `calculate_ai_workflow_cost_capacity` |

### Calculator quickstart (synthetic numbers only)

Request 09 reproduces the fictional cost-of-acceptance model: $500M settled annual volume, $13.5M annual fees, an eight basis-point fee reduction and a 0.5 percentage-point authorization lift. With the supplied retention, margin, cost and independence assumptions, the result is a 2.7% current effective rate, $400,000 annual fee savings and $895,000 net annual contribution from the authorization change ($1,295,000 combined). This is scenario arithmetic, not a quote, recommendation or prediction.

Request 10 models 1,000 AI-workflow starts per month, 90% completion, specified token/model and handling costs, plus stated peak demand and service time. The result is 900 modeled completions, $1,213.20 monthly service-delivery cost, $4,500 modeled revenue, $3,286.80 modeled contribution and eight planning concurrency slots. Costs and capacity are assumptions, not live provider prices or guaranteed throughput.

See the [browser cost-of-acceptance calculator](https://agenticfinancehq.com/tools/cost-of-acceptance) and [AI-workflow model](https://agenticfinancehq.com/tools/ai-workflow-cost-capacity) for context. Do not send real account, card, customer, confidential workflow or identifiable merchant details to this public endpoint.

The examples return public learning resources and illustrative application ideas; they do not establish customer demand or production readiness. Follow the linked project requirements before deploying.

## Reproduce the smoke check

With Python 3, curl and internet access:

```sh
python3 verify.py
```

The script checks HTTP status through curl, JSON-RPC IDs, server identity, the exact eight-tool list and read-only annotations, all eight tool responses, and each numeric output from the two synthetic calculator cases. All ten requests passed against the live public server again on December 26, 2026. The additional discovery regression checks exercise natural-language searches across three sectors, exact kit lookup, honest no-match behavior, full result counts and download links. The original hosted collection passed 40 checks across eight requests on December 24, 2026. After the hosted collection was updated in place, Postman Collection Runner passed all 52 checks across ten requests on December 25, 2026, with zero failures or errors. Requests made using Python's default urllib client returned HTTP 403; use the supported MCP client or the demonstrated curl path.

The collection and verification script are independently authored by Agentic Finance HQ. This is not an official Postman or Stripe product.
