"""Smoke-check all collection requests against the public read-only endpoint."""
import json, subprocess
from pathlib import Path
c=json.loads(Path("afhq-public-mcp.postman_collection.json").read_text())
endpoint=c["variable"][0]["value"]
for item in c["item"]:
    r=item["request"]; payload=json.loads(r["body"]["raw"])
    raw=subprocess.check_output(["curl","--fail","--silent","--show-error","--max-time","15","-X",r["method"],*[part for h in r["header"] for part in ("-H",f"{h['key']}: {h['value']}")],"--data",json.dumps(payload),endpoint],text=True)
    line=next((x[6:] for x in raw.splitlines() if x.startswith("data: ")),None)
    obj=json.loads(line or raw)
    assert obj["id"]==payload["id"] and "error" not in obj
    result=obj["result"]
    if payload["method"]=="initialize": assert result["serverInfo"]["name"]=="afhq-agent-skills"
    elif payload["method"]=="tools/list": assert len(result["tools"])==6 and all(t["annotations"]["readOnlyHint"] for t in result["tools"])
    else:
        assert result.get("isError") is not True
        assert isinstance(result["content"][0]["text"],str)
    print("PASS",item["name"])
