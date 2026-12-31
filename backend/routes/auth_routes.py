from flask import Blueprint,request,jsonify,send_from_directory,current_app
from flask_login import login_user,logout_user,login_required,current_user
from extensions import db
from models import User,Course,Enrollment
bp=Blueprint("auth",__name__)
@bp.get("/login")
def login_page(): return send_from_directory(current_app.config["FRONTEND"],"login.html")
@bp.post("/api/auth/register")
def register():
    d=request.get_json(force=True); name=(d.get("name") or "").strip(); email=(d.get("email") or "").strip().lower(); pw=d.get("password") or ""
    if not name or "@" not in email or len(pw)<6: return jsonify(error="Enter name, valid email and password (6+ chars)."),400
    if User.query.filter_by(email=email).first(): return jsonify(error="Email already registered."),409
    u=User(name=name,email=email,role="student"); u.set_password(pw); db.session.add(u); db.session.flush()
    c=Course.query.first()
    if c: db.session.add(Enrollment(user_id=u.id,course_id=c.id))
    db.session.commit(); login_user(u); return jsonify(user=u.to_dict()),201
@bp.post("/api/auth/login")
def login():
    d=request.get_json(force=True); u=User.query.filter_by(email=(d.get("email") or "").strip().lower()).first()
    if not u or not u.check_password(d.get("password") or ""): return jsonify(error="Invalid email or password."),401
    login_user(u); return jsonify(user=u.to_dict())
@bp.post("/api/auth/logout")
@login_required
def logout(): logout_user(); return jsonify(ok=True)
@bp.get("/api/auth/me")
def me(): return jsonify(user=current_user.to_dict() if current_user.is_authenticated else None)
