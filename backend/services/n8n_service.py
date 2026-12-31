import json, urllib.request, urllib.error
from flask import current_app

def health():
    url = current_app.config["N8N_URL"]
    try:
        req = urllib.request.Request(url + "/healthz")
        with urllib.request.urlopen(req, timeout=3) as r:
            return {"reachable": True, "status": r.status, "url": url}
    except Exception as e:
        return {"reachable": False, "url": url, "error": str(e)}

def execute_flow(webhook, message):
    """Execute an n8n workflow through its Webhook node.

    `webhook` may be a full webhook URL, a path like 'academy-chatbot',
    or 'webhook/academy-chatbot'. Flask POSTs {message, chatInput} to
    {N8N_WEBHOOK_BASE_URL or N8N_URL}/webhook/{path}. The workflow should
    end with a Respond to Webhook node returning JSON/text.
    N8N_API_KEY (REST API) is sent server-side only if configured.
    """
    base = (current_app.config.get("N8N_WEBHOOK_BASE_URL") or current_app.config["N8N_URL"]).rstrip("/")
    w = (webhook or "").strip()
    if w.startswith("http://") or w.startswith("https://"):
        url = w
    else:
        path = w.lstrip("/")
        if path.startswith("webhook/") or path.startswith("webhook-test/"):
            url = f"{base}/{path}"
        else:
            url = f"{base}/webhook/{path}"
    payload = json.dumps({"message": message, "chatInput": message, "input": message}).encode()
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    key = current_app.config.get("N8N_API_KEY")
    if key:
        req.add_header("X-N8N-API-KEY", key)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode(errors="replace")
        try:
            data = json.loads(raw)
        except Exception:
            data = raw
        return True, extract_text(data), data
    except urllib.error.HTTPError as e:
        return False, f"n8n returned HTTP {e.code}. Check the webhook path/URL, that the workflow is Active (production webhook) or listening (test webhook), and that it ends with Respond to Webhook.", None
    except Exception:
        return False, "n8n is not reachable. Start it with 'n8n start' (default http://localhost:5678) or check N8N_URL / N8N_WEBHOOK_BASE_URL, then retry. On the deployed site, N8N_URL must be a publicly reachable HTTPS address.", None

def extract_text(data):
    if isinstance(data, str):
        return data[:4000]
    if isinstance(data, list) and data:
        return extract_text(data[0])
    if isinstance(data, dict):
        for k in ("output", "text", "answer", "result", "response", "message"):
            if isinstance(data.get(k), str) and data[k]:
                return data[k]
    return json.dumps(data)[:4000]
