import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flask import Flask, send_from_directory, jsonify
from config import Config
from extensions import db, login_manager
from models import User
from routes.auth_routes import bp as auth_bp
from routes.course_routes import bp as course_bp
from routes.lesson_routes import bp as lesson_bp
from routes.workflow_routes import bp as workflow_bp
from routes.assignment_routes import bp as assignment_bp
from routes.quiz_routes import bp as quiz_bp
from routes.progress_routes import bp as progress_bp
from routes.admin_routes import bp as admin_bp
from services.seed_service import seed

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND = os.path.join(BASE, "frontend")

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config["FRONTEND"] = FRONTEND
    os.makedirs(os.path.join(BASE, "instance"), exist_ok=True)
    db.init_app(app); login_manager.init_app(app)
    @login_manager.user_loader
    def load_user(uid): return User.query.get(int(uid))
    @login_manager.unauthorized_handler
    def unauthorized(): return jsonify(error="Please log in first."), 401
    for bp in [auth_bp, course_bp, lesson_bp, workflow_bp, assignment_bp, quiz_bp, progress_bp, admin_bp]:
        app.register_blueprint(bp)
    @app.get("/")
    def home(): return send_from_directory(FRONTEND, "index.html")
    @app.get("/<path:page>")
    def pages(page):
        if page.startswith("api/"): return jsonify(error="Not found"), 404
        path = os.path.join(FRONTEND, page)
        if os.path.isfile(path): return send_from_directory(FRONTEND, page)
        if not page.endswith(".html") and os.path.isfile(path + ".html"):
            return send_from_directory(FRONTEND, page + ".html")
        return send_from_directory(FRONTEND, "index.html")
    with app.app_context():
        db.create_all(); seed()
    return app

app = create_app()
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
