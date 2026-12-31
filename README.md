# AI AGENT ACADEMY — Fully Integrated AI Agent Learning Platform

A web-based learning platform where students learn AI Agent development through theory and
hands-on practicals, with **Langflow** integrated as the visual AI workflow engine.
Students register, follow a 10-module course, build workflows in the embedded Langflow lab,
execute them through the platform, submit assignments, take quizzes, track progress and
earn a printable certificate.

**Stack:** HTML5 · CSS3 · Vanilla JavaScript · Python · Flask · Flask-Login ·
Flask-SQLAlchemy · SQLite · Langflow API. **No Docker. No React/Angular/Vue.**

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

Install Langflow separately (its own environment is recommended because it is large):

```bat
pip install langflow
```

Set environment variables (optional; defaults shown). Copy `.env.example` values into
your terminal or system environment:

```bat
set SECRET_KEY=change-me-to-a-long-random-string
set LANGFLOW_URL=http://localhost:7860
set LANGFLOW_API_KEY=your_api_key
```

## Running (two independent processes)

Terminal 1 — Langflow:

```bat
langflow run
```
Langflow: http://localhost:7860

Terminal 2 — Learning platform:

```bat
venv\Scripts\activate
python backend\app.py
```
Learning platform: http://localhost:5000

Flask and Langflow are **two independent processes**. The platform works for lessons,
quizzes and progress even if Langflow is stopped; the lab shows a clear error and the
editor frame stays blank until Langflow is running.

## How the Langflow integration works

- The Practical Lab embeds the real Langflow visual editor in an iframe pointing at
  `LANGFLOW_URL` (default `http://localhost:7860`).
- **Embedding limitation:** depending on Langflow version, auth settings and browser
  security headers, the editor may refuse to render inside an iframe. The lab therefore
  also provides an "Open Langflow in a new tab" fallback and explains the configuration.
  It never substitutes a fake editor or chat widget for the visual builder.
- Execution: Browser → Flask `POST /api/workflows/execute` → Langflow
  `POST /api/v1/run/{flow_id}` with header `x-api-key: LANGFLOW_API_KEY`.
  API keys stay on the backend and are never sent to frontend JavaScript.
- Copy a flow ID from Langflow (API access panel of your saved flow), paste it into the
  lab, enter a message, and execute. Runs are stored in `workflow_runs`.
- Export sample flows into `langflow/flows/`.

## Features

- Landing page, registration/login/logout, password hashing, student/admin roles,
  protected pages.
- DB-backed student dashboard: progress, lessons, quiz scores, assignments, runs.
- 10 modules, each with theory, practical explanation, real-world example, activity,
  practical task and knowledge-check quiz; lesson navigation + Mark as Completed.
- Integrated Langflow practical lab with 4 guided practicals (chatbot, summarisation,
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
    services/          langflow, course, workflow, progress, seed
    models/            user, course, module, lesson, workflow, assignment,
                       submission, quiz, progress (+ enrollments, certificates)
    utils/             security, helpers
  langflow/            README + flows/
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

- Keep `LANGFLOW_API_KEY` and `SECRET_KEY` out of Git; use environment variables.
- For production, use a real secret key, HTTPS, and a production WSGI server.
