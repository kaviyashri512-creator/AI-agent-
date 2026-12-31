from flask import Blueprint,jsonify,request,current_app
from flask_login import login_required,current_user
from models import Workflow,WorkflowRun
from services.langflow_service import health
from services.workflow_service import run_and_record
bp=Blueprint("workflows",__name__)
@bp.get("/api/config")
@login_required
def config(): return jsonify(langflow_url=current_app.config["LANGFLOW_URL"])
@bp.get("/api/langflow/health")
@login_required
def lf_health(): return jsonify(health())
@bp.get("/api/workflows")
@login_required
def workflows(): return jsonify(workflows=[w.to_dict() for w in Workflow.query.all()],
    runs=[x.to_dict() for x in WorkflowRun.query.filter_by(user_id=current_user.id).order_by(WorkflowRun.id.desc()).limit(20).all()])
@bp.post("/api/workflows/execute")
@login_required
def execute():
    d=request.get_json(force=True); flow_id=(d.get("flow_id") or "").strip(); message=(d.get("message") or "").strip()
    if not flow_id: return jsonify(ok=False,error="Enter your Langflow flow ID (from Langflow API access) to execute. Build/save the flow in the embedded editor first."),400
    if not message: return jsonify(ok=False,error="Enter an input message."),400
    ok,output,run=run_and_record(current_user.id,d.get("workflow_id"),flow_id,message)
    return jsonify(ok=ok,output=output,run=run.to_dict()),(200 if ok else 502)
