from flask import Blueprint,jsonify,request
from flask_login import login_required,current_user
from extensions import db
from models import Assignment,Submission
bp=Blueprint("assignments",__name__)
@bp.get("/api/assignments")
@login_required
def assignments():
    subs={s.assignment_id:s for s in Submission.query.filter_by(user_id=current_user.id).all()}
    out=[]
    for a in Assignment.query.all():
        d=a.to_dict(); s=subs.get(a.id); d["submission"]=s.to_dict() if s else None; out.append(d)
    return jsonify(assignments=out)
@bp.post("/api/assignments/<int:aid>/submit")
@login_required
def submit(aid):
    Assignment.query.get_or_404(aid); d=request.get_json(force=True); ev=(d.get("evidence") or "").strip()
    if not ev: return jsonify(error="Add execution evidence (output text / flow ID / notes)."),400
    s=Submission.query.filter_by(user_id=current_user.id,assignment_id=aid).first() or Submission(user_id=current_user.id,assignment_id=aid)
    s.evidence=ev; s.status="submitted"; db.session.add(s); db.session.commit(); return jsonify(submission=s.to_dict())
