import os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-change-me-in-production")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///" + os.path.join(BASE, "instance", "academy.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LANGFLOW_URL = os.environ.get("LANGFLOW_URL", "http://localhost:7860").rstrip("/")
    LANGFLOW_API_KEY = os.environ.get("LANGFLOW_API_KEY", "")
