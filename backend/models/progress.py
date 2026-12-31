from extensions import db
class Progress(db.Model):
    __tablename__='progress'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); lesson_id=db.Column(db.Integer,db.ForeignKey('lessons.id')); completed=db.Column(db.Boolean,default=False)
    __table_args__=(db.UniqueConstraint('user_id','lesson_id'),)
class Certificate(db.Model):
    __tablename__='certificates'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); course_id=db.Column(db.Integer,db.ForeignKey('courses.id'))
    certificate_uid=db.Column(db.String(64),unique=True); issued_on=db.Column(db.String(20))
    def to_dict(self): return {'id':self.id,'course_id':self.course_id,'certificate_uid':self.certificate_uid,'issued_on':self.issued_on}
