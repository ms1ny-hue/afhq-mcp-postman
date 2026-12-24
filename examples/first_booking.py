"""Discover AFHQ's public booking kit over MCP; no login, model call, or local install."""
import json, subprocess
from urllib.parse import urlsplit
from pathlib import Path
config=json.loads((Path(__file__).parent/'copilot.mcp.json').read_text())
endpoint=config['mcpServers']['afhq-agent-skills']['url']
assert endpoint=='https://agenticfinancehq.com/api/mcp'
def rpc(method,params,identity=None):
    body={'jsonrpc':'2.0','method':method,'params':params}
    if identity is not None: body['id']=identity
    result=subprocess.check_output(['curl','--silent','--show-error','--fail','--max-time','20','-X','POST',endpoint,'-H','Content-Type: application/json','-H','Accept: application/json, text/event-stream','--data',json.dumps(body)],text=True)
    if identity is None: return None
    envelope=json.loads(next((line[6:] for line in result.splitlines() if line.startswith('data: ')),result))
    if envelope.get('id')!=identity or 'error' in envelope: raise RuntimeError('MCP request failed: '+method)
    return envelope['result']
server=rpc('initialize',{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'afhq-booking-quickstart','version':'1.0.0'}},1)
print('Connected:',server['serverInfo']['name'],server['serverInfo']['version'])
rpc('notifications/initialized',{})
tools=rpc('tools/list',{},2)['tools']
assert all(t.get('annotations',{}).get('readOnlyHint') is True for t in tools)
print('Discovered',len(tools),'read-only public tools.')
def tool(name,args,identity):
    assert name in [t['name'] for t in tools]
    output=rpc('tools/call',{'name':name,'arguments':args},identity)
    if output.get('isError'):raise RuntimeError('Tool failed: '+name)
    return json.loads(output['content'][0]['text'])
search=tool('search_project_kits',{'query':'booking','limit':3},3)
assert any(kit['slug']=='appointment-booking' for kit in search['items'])
kit=tool('get_project_kit',{'slug':'appointment-booking'},4)
print('Project:',kit['title'])
for key in ('url','demoUrl','downloadUrl'):
    url=kit[key]
    assert urlsplit(url).scheme=='https' and urlsplit(url).hostname=='agenticfinancehq.com'
    print(key,url)
print('First acceptance check: hold slot A, then request overlapping slot B; the second hold must be rejected.')
print('Inspect the downloaded public starter before running node checks.js. No real customer or booking is used.')
