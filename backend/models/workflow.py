from datetime import datetime,timezone
from extensions import db
class Workflow(db.Model):
    __tablename__='workflows'
    id=db.Column(db.Integer,primary_key=True); title=db.Column(db.String(200)); description=db.Column(db.Text,default='')
    structure=db.Column(db.Text,default=''); instructions=db.Column(db.Text,default=''); langflow_flow_id=db.Column(db.String(200),default='')
    lesson_id=db.Column(db.Integer,db.ForeignKey('lessons.id'),nullable=True)
    def to_dict(self): return {'id':self.id,'title':self.title,'description':self.description,'structure':self.structure,'instructions':self.instructions,'langflow_flow_id':self.langflow_flow_id,'lesson_id':self.lesson_id}
class WorkflowRun(db.Model):
    __tablename__='workflow_runs'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); workflow_id=db.Column(db.Integer,db.ForeignKey('workflows.id'),nullable=True)
    flow_id=db.Column(db.String(200),default=''); input_text=db.Column(db.Text,default=''); output_text=db.Column(db.Text,default=''); status=db.Column(db.String(30),default='error')
    created_at=db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc))
    def to_dict(self): return {'id':self.id,'workflow_id':self.workflow_id,'flow_id':self.flow_id,'input':self.input_text,'output':self.output_text,'status':self.status,'created_at':self.created_at.isoformat()}
