import os, sys, importlib.util
os.environ.setdefault("DATABASE_URL", "sqlite:////tmp/academy.db")
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "backend"))
spec = importlib.util.spec_from_file_location("academy_backend_app", os.path.join(BASE, "backend", "app.py"))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
app = module.app
