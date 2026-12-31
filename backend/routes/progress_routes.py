import uuid
from datetime import date
from flask import Blueprint,jsonify
from flask_login import login_required,current_user
from extensions import db
from models import Course,Certificate,Lesson,Progress,Submission,Assignment
from services.progress_service import summary
bp=Blueprint("progress",__name__)
@bp.get("/api/progress")
@login_required
def progress(): return jsonify(progress=summary(current_user.id),user=current_user.to_dict())
@bp.get("/api/certificate")
@login_required
def certificate():
    s=summary(current_user.id); total_assign=Assignment.query.count()
    eligible=(s["lessons_completed"]>=s["lessons_total"] and s["lessons_total"]>0 and s["submissions"]>=total_assign and s["quiz_average"]>=70)
    cert=Certificate.query.filter_by(user_id=current_user.id).first()
    if eligible and not cert:
        course=Course.query.first()
        cert=Certificate(user_id=current_user.id,course_id=course.id,certificate_uid="AAA-"+uuid.uuid4().hex[:10].upper(),issued_on=date.today().isoformat())
        db.session.add(cert); db.session.commit()
    return jsonify(eligible=eligible,certificate=cert.to_dict() if cert else None,progress=s,
      requirements="Complete all lessons, submit all practical assignments, and average 70%+ on quizzes.",user=current_user.to_dict(),
      course=Course.query.first().title if Course.query.first() else "")
