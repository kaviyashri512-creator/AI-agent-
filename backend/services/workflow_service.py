from extensions import db
from models import WorkflowRun
from services.langflow_service import execute_flow
def run_and_record(user_id,workflow_id,flow_id,message):
    ok,output,_=execute_flow(flow_id,message)
    run=WorkflowRun(user_id=user_id,workflow_id=workflow_id or None,flow_id=flow_id,input_text=message,output_text=output,status="success" if ok else "error")
    db.session.add(run); db.session.commit(); return ok,output,run
