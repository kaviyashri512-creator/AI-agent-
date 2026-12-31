# Hosting n8n online for AI Agent Academy

The Academy on Vercel cannot reach `localhost:5678`. Host n8n at a public
HTTPS address, then set that address as `N8N_URL` in Vercel.

**Costs (approx, check current pricing):**
- **Railway Hobby:** ~$5/month including usage credit; n8n + Postgres
  usually fits in it for light use.
- **Render:** ~$7/month web service (Starter) + ~$6/month Postgres.
- **Free tiers:** services sleep and free databases expire/delete data;
  SQLite on ephemeral disk is lost on redeploy. Fine for a 1-day test,
  not for students. Both setups below use Postgres so data persists.

**Security (read first)**
- On first open, n8n asks you to create the **owner account** — do it
  immediately with a strong password; anyone who reaches a fresh n8n
  first becomes its owner.
- `N8N_ENCRYPTION_KEY` must stay **fixed forever**; changing it makes
  stored credentials unreadable. Back it up somewhere private.
- Never put the n8n API key in frontend code. The Academy keeps it
  server-side in Vercel env vars only.
- License note: n8n's Sustainable Use License allows internal /
  non-commercial use. Hosting it so external students build workflows,
  or offering it commercially, needs a commercial/embed agreement with
  n8n (license@n8n.io). Check before charging students.

---

## Option A: Railway (recommended, cheapest)

1. Sign in at railway.com (GitHub login works). New Project ->
   **Deploy from GitHub repo** -> select `AI-agent-`.
   (Or use Railway's one-click n8n template: New -> Template -> n8n,
   which creates n8n + Postgres for you; then skip to step 4.)
2. In the project, **+ New -> Database -> PostgreSQL**.
3. Open the n8n service -> Variables, and add (use Railway variable
   references for the database values):
   ```
   N8N_PORT=5678
   N8N_PROTOCOL=https
   N8N_ENCRYPTION_KEY=<generate a long random string, keep fixed>
   GENERIC_TIMEZONE=Asia/Kolkata
   EXECUTIONS_MODE=regular
   DB_TYPE=postgresdb
   DB_POSTGRESDB_HOST=${{Postgres.PGHOST}}
   DB_POSTGRESDB_PORT=${{Postgres.PGPORT}}
   DB_POSTGRESDB_DATABASE=${{Postgres.PGDATABASE}}
   DB_POSTGRESDB_USER=${{Postgres.PGUSER}}
   DB_POSTGRESDB_PASSWORD=${{Postgres.PGPASSWORD}}
   ```
   `railway.json` + `Dockerfile.railway` in this folder tell Railway to
   run the official `n8nio/n8n` image with a `/healthz` health check.
   If you deployed from the repo root, set the service's config file
   path to `n8n/hosting/railway.json` in Settings.
4. Service -> Settings -> Networking -> **Generate Domain**. You get a
   URL like `https://ai-agent-academy-n8n-production.up.railway.app`.
5. Add two more variables with that domain, then redeploy:
   ```
   N8N_HOST=<your-domain-without-https://>
   WEBHOOK_URL=https://<your-domain>/
   ```
6. (Optional, only if not using Postgres) add a Volume mounted at
   `/home/node/.n8n` so SQLite data survives redeploys.

## Option B: Render (Blueprint)

1. Sign in at render.com. **New -> Blueprint**, connect GitHub, select
   the `AI-agent-` repo.
2. Render reads `render.yaml`. It expects it at the repo root: either
   copy `n8n/hosting/render.yaml` to the root as `render.yaml` first, or
   point the Blueprint path to `n8n/hosting/render.yaml` if asked.
3. Apply. Render creates the n8n web service (official Docker image,
   Starter plan, Singapore region) + a Postgres database, wires the
   `DB_POSTGRESDB_*` variables, and generates `N8N_ENCRYPTION_KEY`.
4. When live, note the URL, e.g.
   `https://ai-agent-academy-n8n.onrender.com`.
5. Service -> Environment: set `N8N_HOST` to the hostname (no https://)
   and `WEBHOOK_URL` to `https://<hostname>/`, then redeploy so webhook
   URLs inside n8n are correct.

---

## After n8n is live (both options)

1. Open the n8n URL and **create the owner account** immediately.
2. Import the Academy workflows: **Workflows -> Import from File** for
   each file in `n8n/workflows/` (chatbot, summarisation, QA, RAG).
3. In each workflow, connect your LLM credential to the Chat Model (and
   Embeddings) nodes, save, and **activate** the workflow.
4. (Optional) Settings -> n8n API -> create an API key.
5. Give nila the public HTTPS URL (and API key if created). nila sets
   in Vercel: `N8N_URL=https://<your-n8n-domain>` (plus `N8N_API_KEY`
   if provided, server-side only) and redeploys the Academy.
6. Open the Academy Practical Lab: the health banner should clear, the
   editor should load, and executing `academy-chatbot` should return a
   real response. If the embedded frame is blocked, use "Open n8n in a
   new tab" — execution through Flask still works.
