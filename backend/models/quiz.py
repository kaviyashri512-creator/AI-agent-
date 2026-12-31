from datetime import datetime,timezone
from extensions import db
class QuizQuestion(db.Model):
    __tablename__='quiz_questions'
    id=db.Column(db.Integer,primary_key=True); module_id=db.Column(db.Integer,db.ForeignKey('modules.id'))
    question=db.Column(db.Text); options=db.Column(db.Text)  # pipe-separated
    answer_index=db.Column(db.Integer); difficulty=db.Column(db.String(30),default='Beginner')
    def to_dict(self,hide=True):
        d={'id':self.id,'module_id':self.module_id,'question':self.question,'options':self.options.split('|'),'difficulty':self.difficulty}
        if not hide: d['answer_index']=self.answer_index
        return d
class QuizResult(db.Model):
    __tablename__='quiz_results'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); module_id=db.Column(db.Integer,db.ForeignKey('modules.id'))
    score=db.Column(db.Float); total=db.Column(db.Integer); created_at=db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc))
    def to_dict(self): return {'id':self.id,'module_id':self.module_id,'score':self.score,'total':self.total,'created_at':self.created_at.isoformat()}
