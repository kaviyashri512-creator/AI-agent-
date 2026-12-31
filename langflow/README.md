# Langflow integration

Langflow runs as a **separate local service** (no Docker).

```bat
pip install langflow
langflow run
```
Default address: http://localhost:7860

The academy embeds that editor in `frontend/practical-lab.html` via an iframe whose
URL comes from `LANGFLOW_URL`. If embedding is blocked by Langflow/browser security
headers or auth, use the "Open Langflow in a new tab" fallback in the lab; execution
still works through Flask.

Execution flow: Browser -> Flask `POST /api/workflows/execute` -> Langflow
`POST /api/v1/run/{flow_id}` with `x-api-key: LANGFLOW_API_KEY` (server-side only).
Copy a flow ID from Langflow's API access panel for your saved flow and paste it in the lab.
Store exported sample flows in `langflow/flows/`.

## Sample flows in this repo

- `flows/01-basic-chatbot.json`
- `flows/02-text-summarisation.json`
- `flows/03-question-answering.json`
- `flows/04-document-rag.json`

Import a sample flow into your local Langflow, connect your LLM provider inside
Langflow (keys stay in Langflow/Flask env, never in frontend), save it, and paste
its flow ID into the Practical Lab. Langflow itself is pulled as a Python package
(`pip install langflow` or `pip install -r requirements-langflow.txt`), not vendored
into this repository.
