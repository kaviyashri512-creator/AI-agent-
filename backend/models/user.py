from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
class User(UserMixin, db.Model):
    __tablename__='users'
    id=db.Column(db.Integer,primary_key=True); name=db.Column(db.String(120),nullable=False)
    email=db.Column(db.String(160),unique=True,nullable=False); password_hash=db.Column(db.String(255),nullable=False)
    role=db.Column(db.String(20),default='student')
    def set_password(self,p): self.password_hash=generate_password_hash(p)
    def check_password(self,p): return check_password_hash(self.password_hash,p)
    def to_dict(self): return {'id':self.id,'name':self.name,'email':self.email,'role':self.role}
