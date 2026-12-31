from models import Lesson, Progress, QuizResult, Submission, WorkflowRun
from utils.helpers import pct
def summary(user_id):
    total=Lesson.query.count(); done=Progress.query.filter_by(user_id=user_id,completed=True).count()
    quizzes=QuizResult.query.filter_by(user_id=user_id).order_by(QuizResult.id.desc()).all()
    return {"lessons_total":total,"lessons_completed":done,"percent":pct(done,total),
      "quiz_average":round(sum(q.score for q in quizzes)/len(quizzes),1) if quizzes else 0,
      "quizzes":[q.to_dict() for q in quizzes[:10]],
      "submissions":Submission.query.filter_by(user_id=user_id).count(),
      "workflow_runs":WorkflowRun.query.filter_by(user_id=user_id).count()}
