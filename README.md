# 🧠 Enterprise ERP Reconciliation Swarm

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangGraph-Agentic_AI-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/LangChain-Orchestration-121D33?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Groq-GPT--OSS--120B-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Pinecone-Vector_DB-0066FF?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-red?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

> **Agentic AI Invoice & Policy Evidence Review with LangGraph, Pinecone and SQLAlchemy**

A local technical prototype that explores invoice reconciliation workflows using synthetic ledger and policy data. It is not connected to a live ERP system and does not authorize payments or approve invoices.

---

# 📖 Overview

This project demonstrates how a bounded LangGraph supervisor can coordinate ledger lookup and policy retrieval to gather evidence for manual invoice review. The ledger lookup uses SQLAlchemy and a configured database; the policy step queries Pinecone with scoped metadata filtering and asks Groq to summarize retrieved evidence.

It is a decision-support demonstration, not autonomous ERP reconciliation or a production-grade financial control.

---

# 🎯 Business Objectives

- Explore structured ledger and policy evidence gathering for invoice review.
- Demonstrate bounded multi-node orchestration instead of open-ended agent routing.
- Make missing ledger evidence explicit.
- Keep all final reconciliation and payment decisions with a human reviewer.

---

# 🏗 System Architecture

```text
Synthetic Invoice + Demo Token
          │
          ▼
  FastAPI Reconciliation Endpoint
          │
          ▼
  Bounded LangGraph Supervisor
    ┌─────────┴─────────┐
    ▼                   ▼
SQLAlchemy Ledger     Pinecone Policy
Lookup                Retrieval
    │                   │
Demo SQL record       L1 FINANCE/GLOBAL
or missing evidence   metadata filter
    └─────────┬─────────┘
              ▼
       Groq Evidence Summary
              │
              ▼
        Manual Review Required
```

---

# 🤖 Multi-Agent Architecture

## Supervisor Agent

Routes to the ledger lookup and policy retrieval once each before evidence synthesis.

## ERP Ledger Agent

Uses asynchronous SQLAlchemy to look up a configured database record; synthetic data is seeded for local demonstrations. A missing record must not be treated as verified.

## Compliance Agent

Retrieves policy excerpts using Pinecone embeddings and metadata filtering, then provides relevant evidence to the model.

## Memory & Checkpoint Layer

Checkpoints remain process-local. State recovery is explicitly unsupported in this prototype.

- Bounded supervisor routes to ledger lookup and policy retrieval exactly once, then summarizes evidence status.
- Async SQLAlchemy lookup returns a real record from the configured database or explicitly reports missing evidence.
- Pinecone retrieval is limited to a fixed L1 FINANCE/GLOBAL demo scope; Groq summarizes retrieved evidence.
- All outcomes require manual review. No automated payment or approval.

---

# 🔐 Secure Retrieval Pipeline

The local endpoint requires a configured demo authorization token. Pinecone retrieval is restricted to the fixed L1 FINANCE/GLOBAL demo scope. Configure the test index using compatible multilingual-e5-large vectors and clearance_required, department and text metadata. Keep credentials in an ignored environment file, and use only synthetic policy documents.

The shared token is not multi-user role-based access control. No confidential invoices or policies should be submitted.

---

# ⚙️ Technology Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| API | FastAPI |
| Workflow | LangGraph / LangChain |
| LLM | Groq GPT-OSS 120B (configurable) |
| Vector store | Pinecone |
| Embeddings | multilingual-e5-large |
| Ledger | SQLAlchemy / local demo data |
| Configuration | Environment variables |

---

# ✨ Engineering Highlights

- Bounded LangGraph routing and explicit manual-review outcomes.
- Real database lookup against a configured synthetic fixture.
- Scoped Pinecone retrieval and configurable namespace.
- Configured demo authentication, with unsafe recovery disabled.
- Credential-free syntax checks and local smoke / mocked retrieval integration tests.

---

# 🚀 Local Deployment

## Clone Repository

```bash
git clone https://github.com/imarpitajaiswal/enterprise-erp-reconciliation-swarm.git
cd enterprise-erp-reconciliation-swarm
python -m venv .venv
source .venv/bin/activate
```

## Install, Configure & Run

Create and activate a virtual environment, install requirements, copy .env.example to .env, and set your own Groq/Pinecone credentials and random ERP_DEMO_TOKEN (at least 32 characters). Optional overrides: GROQ_MODEL (default openai/gpt-oss-120b) and PINECONE_NAMESPACE. Use a populated Pinecone index containing only synthetic policy data, with compatible multilingual-e5-large vectors and metadata fields clearance_required, department and text.

```bash
pip install -r requirements.txt
python -m scripts.seed_demo
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

POST /api/v1/reconcile-invoice with header X-Demo-Token and JSON fields invoice_id (DEMO-001), clearance (L1), dept (FINANCE), raw_document_text (synthetic invoice). A missing invoice must not be considered verified.

## Run Integration Tests

Local smoke checks and mocked policy-retrieval workflow tests are included; they do not replace live Groq/Pinecone verification.

---

# 📊 Enterprise Readiness

### Bounded Execution

The workflow limits each ledger/policy step and requires human review.

### Asynchronous Processing

The SQLAlchemy lookup is asynchronous; provider behavior must still be verified with real services.

### Scoped Retrieval

Metadata filtering limits the local demo retrieval scope; the shared token is not production RBAC.

### Scaling & Deployment

A production ERP integration, durable storage, user-level access controls, observability and external-provider testing remain future work.

---

# 💼 Business Applications

- Prototype invoice evidence collection and exception review.
- Explore policy-aware workflow orchestration with synthetic examples.
- Study risk controls and human-in-the-loop decision support.

---

# 📈 Future Roadmap

- Verify external Groq and Pinecone API integration end to end.
- Add actual invoice field comparison and reconciliation logic.
- Design authorized ERP integration, durable checkpoints and user-based access controls.
- Evaluate workflow correctness and deployment readiness with controlled non-sensitive data.

---

# 🔍 Limitations and Test Status

Single shared local demo token is not multi-user RBAC. Checkpoints are process-local; recovery is explicitly unsupported. SQL lookup does not yet automatically compare extracted invoice amounts or vendors. Do not expose publicly or use confidential data. End-to-end external API testing is pending. The prior integration script has been replaced with a local smoke check.

---

# 🎓 Skills Demonstrated

- Bounded agent workflow design and routing.
- SQLAlchemy database access.
- RAG and Pinecone metadata filters.
- API authentication, regression testing and safe demo configuration.

---

# 👩‍💻 Author

## Arpita Jaiswal

AI/ML Engineer • Generative AI • Agentic AI • RAG

### Connect

- 🌐 [Portfolio](https://arpita-portfolio-puce.vercel.app/)
- 💻 [GitHub](https://github.com/imarpitajaiswal)
- 💼 [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
- ✍️ [Medium](https://medium.com/@imarpitajaiswal)
- 𝕏 [X](https://x.com/imarpitajaiswal)
