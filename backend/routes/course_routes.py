from flask import Blueprint,jsonify
from flask_login import login_required
from models import Course,Module
bp=Blueprint("courses",__name__)
@bp.get("/api/courses")
def courses(): return jsonify(courses=[c.to_dict() for c in Course.query.all()])
@bp.get("/api/courses/<int:cid>")
@login_required
def course(cid):
    c=Course.query.get_or_404(cid); return jsonify(course=c.to_dict())
@bp.get("/api/modules/<int:mid>/quiz")
@login_required
def module_quiz(mid):
    from models import QuizQuestion
    return jsonify(questions=[q.to_dict() for q in QuizQuestion.query.filter_by(module_id=mid).all()])
