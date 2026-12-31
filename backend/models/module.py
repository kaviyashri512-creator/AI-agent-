from extensions import db
class Module(db.Model):
    __tablename__='modules'
    id=db.Column(db.Integer,primary_key=True); course_id=db.Column(db.Integer,db.ForeignKey('courses.id'))
    title=db.Column(db.String(200),nullable=False); description=db.Column(db.Text,default=''); position=db.Column(db.Integer,default=1)
    lessons=db.relationship('Lesson',backref='module',cascade='all,delete-orphan',order_by='Lesson.position')
    def to_dict(self): return {'id':self.id,'course_id':self.course_id,'title':self.title,'description':self.description,'position':self.position,'lessons':[l.to_dict(summary=True) for l in self.lessons]}
