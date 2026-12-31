from flask import Blueprint,jsonify,request,current_app
from flask_login import login_required,current_user
from models import Workflow,WorkflowRun
from services.n8n_service import health
from services.workflow_service import run_and_record
bp=Blueprint("workflows",__name__)
@bp.get("/api/config")
@login_required
def config(): return jsonify(n8n_url=current_app.config["N8N_URL"])
@bp.get("/api/n8n/health")
@login_required
def n8n_health(): return jsonify(health())
@bp.get("/api/workflows")
@login_required
def workflows(): return jsonify(workflows=[w.to_dict() for w in Workflow.query.all()],
    runs=[x.to_dict() for x in WorkflowRun.query.filter_by(user_id=current_user.id).order_by(WorkflowRun.id.desc()).limit(20).all()])
@bp.post("/api/workflows/execute")
@login_required
def execute():
    d=request.get_json(force=True); webhook=(d.get("flow_id") or d.get("webhook") or "").strip(); message=(d.get("message") or "").strip()
    if not webhook: return jsonify(ok=False,error="Enter your n8n webhook path or full webhook URL (from the Webhook node of your active workflow, e.g. academy-chatbot). Build, save and activate the workflow in n8n first."),400
    if not message: return jsonify(ok=False,error="Enter an input message."),400
    ok,output,run=run_and_record(current_user.id,d.get("workflow_id"),webhook,message)
    return jsonify(ok=ok,output=output,run=run.to_dict()),(200 if ok else 502)
