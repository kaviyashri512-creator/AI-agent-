from extensions import db
class Lesson(db.Model):
    __tablename__='lessons'
    id=db.Column(db.Integer,primary_key=True); module_id=db.Column(db.Integer,db.ForeignKey('modules.id'))
    title=db.Column(db.String(200),nullable=False); objectives=db.Column(db.Text,default=''); theory=db.Column(db.Text,default='')
    practical=db.Column(db.Text,default=''); example=db.Column(db.Text,default=''); activity=db.Column(db.Text,default=''); task=db.Column(db.Text,default='')
    video_url=db.Column(db.String(500),default=''); position=db.Column(db.Integer,default=1)
    def to_dict(self,summary=False):
        d={'id':self.id,'module_id':self.module_id,'title':self.title,'position':self.position}
        if not summary: d.update(objectives=self.objectives,theory=self.theory,practical=self.practical,example=self.example,activity=self.activity,task=self.task,video_url=self.video_url)
        return d
