import os, sys
os.environ.setdefault("DATABASE_URL", "sqlite:////tmp/academy.db")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "backend"))
from app import app  # Flask WSGI app for Vercel
