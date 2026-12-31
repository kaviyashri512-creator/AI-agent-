from flask import Blueprint,jsonify,request
from flask_login import login_required,current_user
from extensions import db
from models import Lesson,Progress
bp=Blueprint("lessons",__name__)
@bp.get("/api/lessons/<int:lid>")
@login_required
def lesson(lid):
    l=Lesson.query.get_or_404(lid); d=l.to_dict()
    p=Progress.query.filter_by(user_id=current_user.id,lesson_id=lid).first(); d["completed"]=bool(p and p.completed)
    sibs=Lesson.query.order_by(Lesson.module_id,Lesson.position).all(); ids=[x.id for x in sibs]; i=ids.index(lid)
    d["prev_id"]=ids[i-1] if i>0 else None; d["next_id"]=ids[i+1] if i<len(ids)-1 else None
    return jsonify(lesson=d)
@bp.post("/api/lessons/<int:lid>/complete")
@login_required
def complete(lid):
    Lesson.query.get_or_404(lid)
    p=Progress.query.filter_by(user_id=current_user.id,lesson_id=lid).first() or Progress(user_id=current_user.id,lesson_id=lid)
    p.completed=True; db.session.add(p); db.session.commit(); return jsonify(ok=True,completed=True)
