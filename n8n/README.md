# n8n integration

n8n is the platform's visual workflow engine and runs as a **separate
self-hosted service** (no Docker required).

```bat
npm install -g n8n
n8n start
```

Default address: http://localhost:5678

The academy embeds that editor in `frontend/practical-lab.html` via an iframe whose
URL comes from `N8N_URL`. n8n may block embedding in an iframe depending on its
security headers/auth; if the frame stays blank, use the "Open n8n in a new tab"
fallback in the lab and build there. Execution still works through Flask.

Execution flow: Browser -> Flask `POST /api/workflows/execute` -> n8n
`POST {N8N_URL}/webhook/{path}` with JSON `{message, chatInput}`. The workflow
must be **Active** (production webhook) and end with a **Respond to Webhook**
node returning JSON like `{"output": "..."}`. `N8N_API_KEY` (optional, for the
n8n REST API) stays server-side and is never sent to the browser.

## Sample workflows in this repo

Import via n8n editor: **Workflows -> Import from File**.

- `workflows/01-basic-chatbot.json` — Chat Trigger + Webhook (`academy-chatbot`) -> AI Agent -> Respond to Webhook
- `workflows/02-text-summarisation.json` — Webhook (`academy-summarise`) -> AI Agent -> Respond to Webhook
- `workflows/03-question-answering.json` — Webhook (`academy-qa`) -> AI Agent + memory -> Respond to Webhook
- `workflows/04-document-rag.json` — Webhook (`academy-rag`) -> AI Agent + vector-store retriever tool -> Respond to Webhook (ingestion steps in the sticky note)

After importing: connect your LLM credential to the Chat Model (and Embeddings)
nodes inside n8n, save, activate the workflow, then enter its webhook path
(e.g. `academy-chatbot`) in the Practical Lab and execute.

n8n itself is installed as an npm package / self-hosted service, not vendored
into this repository.

## Hosting n8n online (for the Vercel deployment)

Vercel cannot reach `localhost:5678`. One-click hosting files and a
step-by-step guide for **Railway** and **Render** are in
[`hosting/HOSTING.md`](hosting/HOSTING.md) (`render.yaml`,
`railway.json`, `Dockerfile.railway`). After deploying, set the public
HTTPS address as `N8N_URL` in Vercel and redeploy the Academy.
