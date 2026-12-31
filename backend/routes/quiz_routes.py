from flask import Blueprint,jsonify,request
from flask_login import login_required,current_user
from extensions import db
from models import QuizQuestion,QuizResult
bp=Blueprint("quiz",__name__)
@bp.post("/api/quiz/<int:mid>/submit")
@login_required
def submit(mid):
    d=request.get_json(force=True); answers=d.get("answers") or {}
    qs=QuizQuestion.query.filter_by(module_id=mid).all()
    if not qs: return jsonify(error="No questions for this module."),404
    correct=sum(1 for q in qs if str(answers.get(str(q.id)))==str(q.answer_index))
    score=round(correct*100/len(qs),1)
    r=QuizResult(user_id=current_user.id,module_id=mid,score=score,total=len(qs)); db.session.add(r); db.session.commit()
    return jsonify(score=score,correct=correct,total=len(qs),result=r.to_dict())
@bp.get("/api/quiz/history")
@login_required
def history(): return jsonify(results=[x.to_dict() for x in QuizResult.query.filter_by(user_id=current_user.id).order_by(QuizResult.id.desc()).all()])
