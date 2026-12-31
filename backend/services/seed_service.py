from extensions import db
from models import User, Course, Module, Lesson, QuizQuestion, Workflow, Assignment, Enrollment
from content import MODULES, PRACTICALS

def seed():
    if Course.query.first():
        return
    admin = User(name="Academy Admin", email="admin@academy.local", role="admin"); admin.set_password("admin123")
    demo = User(name="Demo Student", email="student@academy.local", role="student"); demo.set_password("student123")
    db.session.add_all([admin, demo]); db.session.flush()
    course = Course(title="AI Agent Development", description="Learn AI agents through theory and hands-on Langflow practicals.", level="Beginner to Intermediate")
    db.session.add(course); db.session.flush()
    db.session.add(Enrollment(user_id=demo.id, course_id=course.id))
    lessons = []
    for i, (title, theory, practical, example, activity, task, quiz) in enumerate(MODULES, 1):
        mod = Module(course_id=course.id, title=title, description=f"Module {i}: {title}", position=i)
        db.session.add(mod); db.session.flush()
        lesson = Lesson(module_id=mod.id, title=title, position=1,
            objectives=f"Understand {title.lower()}; apply it in a practical task; check knowledge with a quiz.",
            theory=theory, practical=practical, example=example, activity=activity, task=task)
        db.session.add(lesson); db.session.flush(); lessons.append(lesson)
        for q, opts, ans in quiz:
            db.session.add(QuizQuestion(module_id=mod.id, question=q, options="|".join(opts), answer_index=ans,
                                        difficulty="Beginner" if i <= 4 else "Intermediate" if i <= 8 else "Advanced"))
    for i, (title, desc, structure, instructions) in enumerate(PRACTICALS):
        wf = Workflow(title=title, description=desc, structure=structure, instructions=instructions,
                      lesson_id=lessons[min(5 + i, 9)].id)
        db.session.add(wf); db.session.flush()
        db.session.add(Assignment(title=title, description=desc + " Structure: " + structure,
                                  difficulty=["Beginner","Beginner","Intermediate","Advanced"][i], workflow_id=wf.id))
    db.session.commit()
