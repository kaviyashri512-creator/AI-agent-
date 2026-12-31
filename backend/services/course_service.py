from models import Course
def list_courses(): return [c.to_dict() for c in Course.query.all()]
