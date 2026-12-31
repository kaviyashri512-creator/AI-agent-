from datetime import datetime,timezone
from extensions import db
class Submission(db.Model):
    __tablename__='submissions'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); assignment_id=db.Column(db.Integer,db.ForeignKey('assignments.id'))
    evidence=db.Column(db.Text,default=''); status=db.Column(db.String(30),default='submitted'); marks=db.Column(db.Float,nullable=True); feedback=db.Column(db.Text,default='')
    created_at=db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc))
    def to_dict(self): return {'id':self.id,'assignment_id':self.assignment_id,'evidence':self.evidence,'status':self.status,'marks':self.marks,'feedback':self.feedback}
