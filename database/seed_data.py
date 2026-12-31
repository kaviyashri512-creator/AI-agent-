"""Seed demo data. The app also seeds automatically on first run.
Usage (from project root): python database/seed_data.py"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"backend"))
from app import create_app
from extensions import db
from services.seed_service import seed
app=create_app()
with app.app_context():
    db.create_all(); seed(); print("Seed complete. Demo: student@academy.local/student123  Admin: admin@academy.local/admin123")
