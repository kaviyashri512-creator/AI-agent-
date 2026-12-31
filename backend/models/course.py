from extensions import db
class Course(db.Model):
    __tablename__='courses'
    id=db.Column(db.Integer,primary_key=True); title=db.Column(db.String(200),nullable=False)
    description=db.Column(db.Text,default=''); level=db.Column(db.String(50),default='Beginner')
    modules=db.relationship('Module',backref='course',cascade='all,delete-orphan',order_by='Module.position')
    def to_dict(self): return {'id':self.id,'title':self.title,'description':self.description,'level':self.level,'modules':[m.to_dict() for m in self.modules]}
class Enrollment(db.Model):
    __tablename__='enrollments'
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey('users.id')); course_id=db.Column(db.Integer,db.ForeignKey('courses.id'))
    __table_args__=(db.UniqueConstraint('user_id','course_id'),)
