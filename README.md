# Enterprise ERP Reconciliation Swarm

Local Agentic AI prototype: FastAPI, LangGraph, SQLAlchemy, Pinecone and Groq. Demonstrates evidence collection for manual invoice review, not a live ERP integration.

## Implemented workflow

- Bounded supervisor routes to ledger lookup and policy retrieval exactly once, then summarizes evidence status.
- Async SQLAlchemy lookup returns a real record from the configured database or explicitly reports missing evidence.
- Pinecone retrieval is limited to a fixed L1 FINANCE/GLOBAL demo scope; Groq summarizes retrieved evidence.
- All outcomes require manual review. No automated payment or approval.

## Run locally

Create and activate a virtual environment, install requirements, copy .env.example to .env, and set your own Groq/Pinecone credentials and random ERP_DEMO_TOKEN (at least 32 characters). Optional overrides: GROQ_MODEL (default openai/gpt-oss-120b) and PINECONE_NAMESPACE. Use a populated Pinecone index containing only synthetic policy data, with compatible multilingual-e5-large vectors and metadata fields clearance_required, department and text.

```bash
pip install -r requirements.txt
python -m scripts.seed_demo
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

POST /api/v1/reconcile-invoice with header X-Demo-Token and JSON fields invoice_id (DEMO-001), clearance (L1), dept (FINANCE), raw_document_text (synthetic invoice). A missing invoice must not be considered verified.

## Limits

Single shared local demo token is not multi-user RBAC. Checkpoints are process-local; recovery is explicitly unsupported. SQL lookup does not yet automatically compare extracted invoice amounts or vendors. Do not expose publicly or use confidential data. End-to-end external API testing is pending. The prior integration script has been replaced with a local smoke check.

[GitHub profile](https://github.com/imarpitajaiswal)
