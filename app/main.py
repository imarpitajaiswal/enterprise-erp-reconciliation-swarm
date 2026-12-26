import os
import secrets
import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, Body, HTTPException, Header, Depends
from langchain_core.messages import HumanMessage
from app.agents.graph import compiled_swarm
from app.database import init_enterprise_db_schema
from dotenv import load_dotenv

load_dotenv()

def require_demo_token(x_demo_token: str = Header(default="")):
    expected = os.getenv("ERP_DEMO_TOKEN", "")
    if len(expected) < 32:
        raise HTTPException(503, "Configure a local ERP demo token")
    if not secrets.compare_digest(x_demo_token.encode(), expected.encode()):
        raise HTTPException(401, "Invalid demo token")

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_enterprise_db_schema()
    yield

app = FastAPI(title="ERP Reconciliation Prototype", lifespan=lifespan)

@app.get("/health")
async def health_check():
    return {"status": "operational", "checkpoint_scope": "process memory"}

@app.post("/api/v1/reconcile-invoice", dependencies=[Depends(require_demo_token)])
async def execute_swarm_reconciliation(
    invoice_id: str = Body(..., min_length=1, max_length=100),
    clearance: str = Body(...),
    dept: str = Body(...),
    raw_document_text: str = Body(..., min_length=1, max_length=20000),
):
    # Single local demo role; caller cannot elevate its privileges.
    if clearance != "L1" or dept != "FINANCE":
        raise HTTPException(403, "Only the L1 FINANCE demo scope is permitted")
    thread_id = uuid.uuid4().hex
    config = {"configurable": {"thread_id": thread_id}, "recursion_limit": 12}
    state = {"messages": [HumanMessage(content=raw_document_text)],
             "document_text": raw_document_text, "clearance_level": "L1",
             "department": "FINANCE", "target_invoice_id": invoice_id}
    try:
        result = await compiled_swarm.ainvoke(state, config=config)
    except Exception:
        raise HTTPException(502, "Reconciliation dependency failed") from None
    return {"thread_id": thread_id, "reconciliation_state": result["reconciliation_status"],
            "resolution_summary": result["messages"][-1].content,
            "evidence": [m.content for m in result["messages"][1:-1]]}

@app.post("/api/v1/swarm/recover-state", dependencies=[Depends(require_demo_token)])
async def recover_halted_swarm_thread(thread_id: str = Body(...), corrective_input: str = Body(...)):
    # No manual override or arbitrary checkpoint access in the local demo.
    raise HTTPException(501, "Recovery is not implemented; start a new review")
