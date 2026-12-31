from extensions import db
class Assignment(db.Model):
    __tablename__='assignments'
    id=db.Column(db.Integer,primary_key=True); title=db.Column(db.String(200)); description=db.Column(db.Text,default='')
    difficulty=db.Column(db.String(30),default='Beginner'); workflow_id=db.Column(db.Integer,db.ForeignKey('workflows.id'),nullable=True)
    def to_dict(self): return {'id':self.id,'title':self.title,'description':self.description,'difficulty':self.difficulty,'workflow_id':self.workflow_id}
