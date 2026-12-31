import os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-change-me-in-production")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(BASE, "instance", "academy.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # n8n visual workflow engine (self-hosted). Default local address:
    N8N_URL = os.environ.get("N8N_URL", "http://localhost:5678").rstrip("/")
    # Optional n8n REST API key (Settings -> n8n API). Server-side only.
    N8N_API_KEY = os.environ.get("N8N_API_KEY", "")
    # Optional separate base for webhook execution (defaults to N8N_URL).
    N8N_WEBHOOK_BASE_URL = os.environ.get("N8N_WEBHOOK_BASE_URL", "").rstrip("/")
