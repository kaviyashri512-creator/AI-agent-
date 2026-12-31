from functools import wraps
from flask import jsonify
from flask_login import current_user
def admin_required(fn):
    @wraps(fn)
    def wrap(*a, **k):
        if not current_user.is_authenticated or current_user.role != "admin":
            return jsonify(error="Admin access required"), 403
        return fn(*a, **k)
    return wrap
