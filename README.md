# AI AGENT ACADEMY — Fully Integrated AI Agent Learning Platform

A web-based learning platform where students learn AI Agent development through theory and
hands-on practicals, with **n8n** integrated as the visual AI workflow engine.
Students register, follow a 10-module course, build workflows in the embedded n8n lab,
execute them through the platform, submit assignments, take quizzes, track progress and
earn a printable certificate.

**Stack:** HTML5 · CSS3 · Vanilla JavaScript · Python · Flask · Flask-Login ·
Flask-SQLAlchemy · SQLite · n8n API. **No Docker. No React/Angular/Vue.**

## Demo accounts (seeded automatically)

| Role | Email | Password |
|---|---|---|
| Admin | admin@academy.local | admin123 |
| Student | student@academy.local | student123 |

Change these before any real deployment.

## Windows setup (no Docker)

Prerequisites: Python 3.10+ installed (tick "Add Python to PATH"), VS Code optional.

Open Command Prompt / PowerShell in the project folder:

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Install n8n separately with Node.js 18+ (or use your existing self-hosted n8n):

```bat
npm install -g n8n
```

Set environment variables (optional; defaults shown). Copy `.env.example` values into
your terminal or system environment:

```bat
set SECRET_KEY=change-me-to-a-long-random-string
set N8N_URL=http://localhost:5678
set N8N_API_KEY=
set N8N_WEBHOOK_BASE_URL=
```

## Running (two independent processes)

Terminal 1 — n8n:

```bat
n8n start
```
n8n: http://localhost:5678

Terminal 2 — Learning platform:

```bat
venv\Scripts\activate
python backend\app.py
```
Learning platform: http://localhost:5000

Flask and n8n are **two independent processes**. The platform works for lessons,
quizzes and progress even if n8n is stopped; the lab shows a clear error and the
editor frame stays blank until n8n is running.

## How the n8n integration works

- The Practical Lab embeds the real n8n visual editor in an iframe pointing at
  `N8N_URL` (default `http://localhost:5678`).
- **Embedding limitation:** depending on n8n version, auth settings and browser
  security headers, the editor may refuse to render inside an iframe. The lab therefore
  also provides an "Open n8n in a new tab" fallback and explains the configuration.
  It never substitutes a fake editor or chat widget for the visual builder.
- Execution: Browser → Flask `POST /api/workflows/execute` → n8n
  `POST {N8N_URL}/webhook/{path}` with JSON `{message, chatInput}`. The workflow
  must be Active and end with Respond to Webhook returning `{"output": "..."}`.
  `N8N_API_KEY` (optional REST API key) stays on the backend, never in frontend JS.
- Enter the webhook path (e.g. `academy-chatbot`) or full webhook URL in the
  lab, enter a message, and execute. Runs are stored in `workflow_runs`.
- Sample workflows are in `n8n/workflows/` (import via n8n → Workflows → Import from File).

## Features

- Landing page, registration/login/logout, password hashing, student/admin roles,
  protected pages.
- DB-backed student dashboard: progress, lessons, quiz scores, assignments, runs.
- 10 modules, each with theory, practical explanation, real-world example, activity,
  practical task and knowledge-check quiz; lesson navigation + Mark as Completed.
- Integrated n8n practical lab with 4 guided practicals (chatbot, summarisation,
  QA agent, RAG document QA), execution output, submission and run history.
- Assignments with evidence submission, status, marks/feedback (admin grading API).
- DB-backed quizzes with automatic scoring and history.
- Progress tracking with visual bars; printable certificate with unique ID after:
  all lessons complete + all assignments submitted + quiz average ≥ 70%.
- Admin panel: stats, students, CRUD APIs for courses/modules/lessons/assignments/
  quiz questions, submission grading.

## Project structure

```
ai-agent-academy/
  frontend/            HTML pages, css/, js/, assets/
  backend/             app.py, config.py, extensions.py, content.py (seed content)
    routes/            auth, course, lesson, workflow, assignment, quiz, progress, admin
    services/          n8n, course, workflow, progress, seed
    models/            user, course, module, lesson, workflow, assignment,
                       submission, quiz, progress (+ enrollments, certificates)
    utils/             security, helpers
  n8n/             README + workflows/
  database/            schema.sql, seed_data.py
  instance/            academy.db (generated automatically)
  requirements.txt  .env.example  .gitignore  README.md
```

## Database

SQLite via SQLAlchemy; tables: users, courses, modules, lessons, enrollments, workflows,
workflow_runs, assignments, submissions, quiz_questions, quiz_results, progress,
certificates. Created and seeded automatically on first run
(or run `python database\seed_data.py`).

## Notes

- Keep `N8N_API_KEY` and `SECRET_KEY` out of Git; use environment variables.
- Deployed (e.g. Vercel): set `N8N_URL` to a publicly reachable HTTPS n8n address;
  `localhost:5678` only works when Flask and n8n run on the same machine.
- For production, use a real secret key, HTTPS, and a production WSGI server.
