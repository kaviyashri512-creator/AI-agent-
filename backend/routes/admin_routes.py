from flask import Blueprint, jsonify, request
from flask_login import login_required
from extensions import db
from models import User, Course, Module, Lesson, Assignment, QuizQuestion, WorkflowRun, Submission
from utils.security import admin_required
bp = Blueprint("admin", __name__)
MODELS = {"courses": Course, "modules": Module, "lessons": Lesson, "assignments": Assignment, "quiz_questions": QuizQuestion}
FIELDS = {
 "courses": ["title","description","level"],
 "modules": ["course_id","title","description","position"],
 "lessons": ["module_id","title","objectives","theory","practical","example","activity","task","video_url","position"],
 "assignments": ["title","description","difficulty","workflow_id"],
 "quiz_questions": ["module_id","question","options","answer_index","difficulty"],
}
@bp.get("/api/admin/stats")
@login_required
@admin_required
def stats():
    return jsonify(students=User.query.filter_by(role="student").count(), courses=Course.query.count(),
        modules=Module.query.count(), lessons=Lesson.query.count(), assignments=Assignment.query.count(),
        submissions=Submission.query.count(), workflow_runs=WorkflowRun.query.count(),
        users=[u.to_dict() for u in User.query.all()])
@bp.route("/api/admin/<kind>", methods=["GET","POST"])
@login_required
@admin_required
def collection(kind):
    model = MODELS.get(kind)
    if not model: return jsonify(error="Unknown resource"), 404
    if request.method == "GET":
        return jsonify(items=[x.to_dict(hide=False) if kind=="quiz_questions" else x.to_dict() for x in model.query.all()])
    d = request.get_json(force=True)
    obj = model(**{k: d[k] for k in FIELDS[kind] if k in d})
    db.session.add(obj); db.session.commit()
    return jsonify(item=obj.to_dict()), 201
@bp.route("/api/admin/<kind>/<int:item_id>", methods=["PUT","DELETE"])
@login_required
@admin_required
def item(kind, item_id):
    model = MODELS.get(kind)
    if not model: return jsonify(error="Unknown resource"), 404
    obj = model.query.get_or_404(item_id)
    if request.method == "DELETE":
        db.session.delete(obj); db.session.commit(); return jsonify(ok=True)
    d = request.get_json(force=True)
    for k in FIELDS[kind]:
        if k in d: setattr(obj, k, d[k])
    db.session.commit(); return jsonify(item=obj.to_dict())
@bp.put("/api/admin/submissions/<int:sid>/grade")
@login_required
@admin_required
def grade(sid):
    s = Submission.query.get_or_404(sid); d = request.get_json(force=True)
    s.marks = d.get("marks"); s.feedback = d.get("feedback",""); s.status = "graded"
    db.session.commit(); return jsonify(submission=s.to_dict())
