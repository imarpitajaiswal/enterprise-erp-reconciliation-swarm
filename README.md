# Enterprise ERP Reconciliation Swarm

An **Agentic AI prototype** exploring invoice reconciliation and policy retrieval with LangGraph, FastAPI, Groq, Pinecone and SQLAlchemy. It demonstrates workflow design using simulated procurement data, not an integration with a live ERP system.

## Implemented workflow

- [Supervisor](app/agents/graph.py): model-based routing between ledger and compliance nodes, with in-memory checkpoints.
- [Ledger node](app/agents/nodes.py): constructs a mock invoice record; it does not query the SQL database.
- [Compliance node](app/agents/nodes.py): retrieves policy context using [Pinecone embeddings and metadata filters](app/vector/pinecone_store.py).
- [Database schema](app/database.py): asynchronous SQLAlchemy invoice model and schema initialization.
- [API](app/main.py): reconciliation and state-recovery endpoints.

## Run locally

Use a virtual environment and synthetic documents only.

```bash
python -m venv .venv
pip install -r requirements.txt
```

Activate the environment before installing dependencies. Copy .env.example to an ignored .env and set GROQ_API_KEY, PINECONE_API_KEY and a compatible populated PINECONE_INDEX_NAME. The default database is local SQLite. Start with:

```bash
uvicorn app.main:app --reload --port 8000
python -m scripts.verify_swarm
```

Run the second command in another terminal. The script exercises API scenarios; its existence does not establish passing automated tests.

## Scope and limitations

- Ledger validation is simulated. Actual SQL lookup and reconciliation logic remain to be implemented.
- The API trusts caller-provided clearance and department; metadata filters are not authenticated authorization. Do not use confidential data or expose the API publicly.
- Checkpoints are in memory, not durable across restarts. Human approval is not implemented.
- Routing uses model text and needs structured validation, bounded execution and failure tests.
- End-to-end runtime behavior has not been independently verified in this review.

[GitHub profile](https://github.com/imarpitajaiswal) · [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
