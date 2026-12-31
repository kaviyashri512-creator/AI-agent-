import json, urllib.request, urllib.error
from flask import current_app
def health():
    url=current_app.config["LANGFLOW_URL"]
    try:
        with urllib.request.urlopen(url+"/health",timeout=3) as r: return {"reachable":True,"status":r.status,"url":url}
    except Exception as e: return {"reachable":False,"url":url,"error":str(e)}
def execute_flow(flow_id,message):
    """POST to Langflow documented run endpoint: /api/v1/run/{flow_id}"""
    url=f"{current_app.config['LANGFLOW_URL']}/api/v1/run/{flow_id}"
    payload=json.dumps({"input_value":message,"output_type":"chat","input_type":"chat"}).encode()
    req=urllib.request.Request(url,data=payload,headers={"Content-Type":"application/json"})
    key=current_app.config.get("LANGFLOW_API_KEY")
    if key: req.add_header("x-api-key",key)
    try:
        with urllib.request.urlopen(req,timeout=60) as r: data=json.loads(r.read().decode())
        return True, extract_text(data), data
    except urllib.error.HTTPError as e:
        return False, f"Langflow returned HTTP {e.code}. Check flow ID, API key and flow configuration.", None
    except Exception:
        return False, "Langflow is not reachable. Start it with 'langflow run' (default http://localhost:7860), check LANGFLOW_URL, then retry.", None
def extract_text(data):
    try:
        outs=data.get("outputs",[])
        for o in outs:
            for item in o.get("outputs",[]):
                res=item.get("results",{})
                msg=res.get("message",{})
                if isinstance(msg,dict) and msg.get("text"): return msg["text"]
                if item.get("outputs",{}).get("message",{}).get("message"): return item["outputs"]["message"]["message"]
    except Exception: pass
    return json.dumps(data)[:4000]
