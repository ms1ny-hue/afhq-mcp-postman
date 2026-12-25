import json
from pathlib import Path

endpoint="https://agenticfinancehq.com/api/mcp"
def item(name,method,params,expect,number,description):
    body={"jsonrpc":"2.0","id":number,"method":method,"params":params}
    script=[
        'pm.test("HTTP 200", () => pm.response.to.have.status(200));',
        'const raw = pm.response.text();',
        'const line = raw.split(/\\r?\\n/).find(s => s.startsWith("data: "));',
        'const envelope = JSON.parse(line ? line.slice(6) : raw);',
        f'pm.test("JSON-RPC id matches", () => pm.expect(envelope.id).to.eql({number}));',
        'pm.test("No JSON-RPC error", () => pm.expect(envelope.error).to.be.undefined);',
        'pm.test("Expected result", () => pm.expect(envelope.result).to.be.an("object"));',
        expect
    ]
    return {"name":name,"request":{"method":"POST","header":[{"key":"Content-Type","value":"application/json"},{"key":"Accept","value":"application/json, text/event-stream"}],"url":"{{mcp_endpoint}}","description":description,"body":{"mode":"raw","raw":json.dumps(body,indent=2),"options":{"raw":{"language":"json"}}}},"event":[{"listen":"test","script":{"type":"text/javascript","exec":script}}]}
requests=[
item("01 Initialize","initialize",{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"afhq-postman","version":"1.0.0"}},"pm.test('Server identity', () => pm.expect(envelope.result.serverInfo.name).to.eql('afhq-agent-skills'));",1,"Negotiate the MCP protocol. The endpoint is public and stateless; no account or API key is required."),
item("02 List available tools","tools/list",{},'pm.test(\'Eight read-only public tools\', () => { const names = ["search_skills", "get_skill_metadata", "get_free_skill", "find_applications", "search_project_kits", "get_project_kit", "calculate_cost_of_acceptance", "calculate_ai_workflow_cost_capacity"]; pm.expect(envelope.result.tools.map(t => t.name).sort()).to.eql(names.sort()); envelope.result.tools.forEach(t => {pm.expect(t.annotations.readOnlyHint).to.eql(true); pm.expect(t.annotations.destructiveHint).to.eql(false); pm.expect(t.annotations.openWorldHint).to.eql(false); if(t.name.startsWith("calculate_")) pm.expect(t.annotations.idempotentHint).to.eql(true);}); });',2,"Inspect the public contract before using any tool."),
]
def call(name,args,n,description,checks=""):
    return item(f"{n:02} "+name,"tools/call",{"name":name,"arguments":args},"pm.test('Tool returned content', () => {pm.expect(envelope.result.isError).not.to.eql(true); pm.expect(envelope.result.content[0].text).to.be.a('string');}); "+checks,n,description)
requests += [
call("search_skills",{"query":"webhook","limit":3},3,"Find reusable public skills for event-driven applications."),
call("get_skill_metadata",{"name":"feature-spec-to-build"},4,"Inspect exact skill metadata, not private prompt contents."),
call("get_free_skill",{"name":"feature-spec-to-build"},5,"Read an original public starter for turning a feature spec into implementation."),
call("find_applications",{"query":"booking","limit":3},6,"Discover example applications, not evidence of validated market demand."),
call("search_project_kits",{"query":"booking","limit":3},7,"Find runnable project starters by business problem."),
call("get_project_kit",{"slug":"appointment-booking"},8,"Retrieve public architecture, implementation steps and starter links; no execution or transaction."),
call("calculate_cost_of_acceptance",{'settled': 500000000, 'variableFees': 12750000, 'fixedFees': 750000, 'priceBps': 8, 'attempted': 550000000, 'liftPoints': 0.5, 'retainedPct': 95, 'marginPct': 40, 'incrementalCost': 150000, 'independent': True},9,"Model a fictional annual processor-price and authorization improvement using numeric assumptions only; no account information or payment action.","pm.test('Synthetic economics, annual USD', () => { const out=JSON.parse(envelope.result.content[0].text); pm.expect(out.results.rate).to.be.closeTo(0.027,1e-9); pm.expect(out.results.feeSavings).to.eql(400000); pm.expect(out.results.netContribution).to.eql(895000); pm.expect(out.results.total).to.eql(1295000); pm.expect(out.source).to.eql('https://agenticfinancehq.com/tools/cost-of-acceptance'); });"),
call("calculate_ai_workflow_cost_capacity",{'jobs': 1000, 'completionPct': 90, 'steps': 3, 'inputTokens': 1000, 'outputTokens': 200, 'inputRate': 2, 'outputRate': 10, 'extraCallsPct': 10, 'humanPct': 20, 'humanMinutes': 5, 'humanHourly': 60, 'otherPerJob': 0.1, 'fixedMonthly': 100, 'pricePerCompleted': 5, 'peakPerMinute': 12, 'p95Seconds': 30, 'headroomPct': 25},10,"Estimate monthly workflow delivery cost, contribution and planning concurrency from fictional inputs; not a provider price lookup or capacity guarantee.","pm.test('Synthetic workflow economics and capacity', () => { const out=JSON.parse(envelope.result.content[0].text); pm.expect(out.results.completed).to.eql(900); pm.expect(out.results.totalMonthly).to.be.closeTo(1213.2,1e-6); pm.expect(out.results.revenue).to.eql(4500); pm.expect(out.results.contributionMonthly).to.be.closeTo(3286.8,1e-6); pm.expect(out.results.concurrency).to.eql(8); pm.expect(out.source).to.eql('https://agenticfinancehq.com/tools/ai-workflow-cost-capacity'); });"),
]
collection={"info":{"name":"Agentic Finance HQ | Public MCP API","schema":"https://schema.getpostman.com/json/collection/v2.1.0/collection.json","description":"Inspect and call AFHQ’s eight public read-only MCP tools, including two numeric scenario calculators. Synthetic inputs only; do not submit confidential data. No credentials, no private content, no purchases. Independent developer resource at https://agenticfinancehq.com/resources/agent-skills."},"variable":[{"key":"mcp_endpoint","value":endpoint,"type":"string"}],"item":requests}
Path("afhq-public-mcp.postman_collection.json").write_text(json.dumps(collection,indent=2)+"\n")
