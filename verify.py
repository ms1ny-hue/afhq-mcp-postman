"""Smoke-check all collection requests against the public read-only endpoint."""
import json, subprocess, math
from pathlib import Path
c=json.loads(Path("afhq-public-mcp.postman_collection.json").read_text())
endpoint=c["variable"][0]["value"]
assert endpoint=="https://agenticfinancehq.com/api/mcp"
EXPECTED_TOOLS={'search_skills','get_skill_metadata','get_free_skill','find_applications','search_project_kits','get_project_kit','calculate_cost_of_acceptance','calculate_ai_workflow_cost_capacity'}
assert len(c["item"])==10

for item in c["item"]:
    r=item["request"]; payload=json.loads(r["body"]["raw"])
    raw=subprocess.check_output(["curl","--fail","--silent","--show-error","--max-time","15","-X",r["method"],*[part for h in r["header"] for part in ("-H",f"{h['key']}: {h['value']}")],"--data",json.dumps(payload),endpoint],text=True)
    line=next((x[6:] for x in raw.splitlines() if x.startswith("data: ")),None)
    obj=json.loads(line or raw)
    assert obj["id"]==payload["id"] and "error" not in obj
    result=obj["result"]
    if payload["method"]=="initialize": assert result["serverInfo"]["name"]=="afhq-agent-skills"
    elif payload["method"]=="tools/list":
        assert len(result["tools"])==8 and {t["name"] for t in result["tools"]}==EXPECTED_TOOLS
        assert all(t["annotations"]["readOnlyHint"] is True and t["annotations"]["destructiveHint"] is False and t["annotations"]["openWorldHint"] is False for t in result["tools"])
        assert all(t["annotations"].get("idempotentHint") is True for t in result["tools"] if t["name"].startswith("calculate_"))

    else:
        assert result.get("isError") is not True
        assert isinstance(result["content"][0]["text"],str)
        name=payload["params"]["name"]
        if name.startswith("calculate_"):
            data=json.loads(result["content"][0]["text"])
            expected,source=(
                ({"fees":13500000,"rate":0.027,"feeSavings":400000,"approved":2750000,"retained":2612500,"grossContribution":1045000,"netContribution":895000,"total":1295000},"cost-of-acceptance")
                if name=="calculate_cost_of_acceptance" else
                ({"completed":900,"modelCostPerJob":0.0132,"humanCostPerJob":1,"variablePerJob":1.1132,"variableMonthly":1113.2,"totalMonthly":1213.2,"revenue":4500,"contributionMonthly":3286.8,"averageCostPerCompleted":1.348,"marginPct":73.04,"contributionPerStarted":3.3868,"breakEvenStarts":30,"concurrency":8},"ai-workflow-cost-capacity")
            )
            assert set(data["results"])==set(expected)
            assert all(math.isclose(data["results"][k],v,rel_tol=1e-9,abs_tol=1e-9) for k,v in expected.items())
            assert data["source"]=="https://agenticfinancehq.com/tools/"+source
            assert data["units"] and data["limitations"]

    print("PASS",item["name"])

# Regression: avoid dead ends for ordinary business descriptions, without
# presenting unrelated catalog suggestions as an exact match.
def call_tool(name, args, request_id):
    body={"jsonrpc":"2.0","id":request_id,"method":"tools/call","params":{"name":name,"arguments":args}}
    raw=subprocess.check_output(["curl","--fail","--silent","--show-error","--max-time","15","-H","Content-Type: application/json","-H","Accept: application/json, text/event-stream","--data",json.dumps(body),endpoint],text=True)
    response=json.loads(next((x[6:] for x in raw.splitlines() if x.startswith("data: ")),raw))
    assert response["id"]==request_id and "error" not in response
    assert response["result"].get("isError") is not True
    return json.loads(response["result"]["content"][0]["text"])
for i,(query,slug) in enumerate([
    ("clinic scheduling","appointment-booking"),
    ("sell access to an online class","course-access"),
    ("law firm document intake workflow","document-intake")
]):
    r=call_tool("search_project_kits",{"query":query},100+i*2)
    assert r["items"][0]["slug"]==slug and r["matchMode"] in {"all_terms","partial_terms"}
    kit=call_tool("get_project_kit",{"slug":slug},101+i*2)
    assert kit["slug"]==slug
    base="https://agenticfinancehq.com"
    assert kit["url"]==base+"/resources/project-kits/"+slug
    assert kit["demoUrl"]==base+"/project-kits/"+slug+"/demo"
    assert kit["downloadUrl"]==base+"/project-kits/"+slug+".zip"
    assert kit["skillUrl"]==base+"/project-kits/"+slug+"/SKILL.md"
    print("PASS discovery and exact starter",slug)
miss=call_tool("search_project_kits",{"query":"quantum astronomy telescope"},110)
assert miss["total"]==0 and miss["items"]==[] and miss["matchMode"]=="none"
assert len(miss["suggestions"])==3 and miss["nextStep"]
skills=call_tool("search_skills",{"limit":1},111)
assert len(skills["items"])==1 and skills["total"]>1
print("PASS no-match recovery and total count")
