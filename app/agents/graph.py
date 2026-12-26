from typing import Annotated, TypedDict, Literal
import operator
from langchain_core.messages import BaseMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from app.agents.nodes import erp_auditor_node, compliance_specialist_node

class SwarmAgentState(TypedDict, total=False):
    messages: Annotated[list[BaseMessage], operator.add]
    next_node: str
    clearance_level: str
    department: str
    target_invoice_id: str
    document_text: str
    reconciliation_status: str
    ledger_checked: bool
    policy_checked: bool
    policy_evidence_found: bool

def run_supervisor_router(state: SwarmAgentState):
    if not state.get("ledger_checked"):
        return {"next_node": "erp_auditor"}
    if not state.get("policy_checked"):
        return {"next_node": "compliance_specialist"}
    return {"next_node": "FINISH"}

def summarize(state: SwarmAgentState):
    ledger = state.get("reconciliation_status", "UNKNOWN")
    policy = "FOUND" if state.get("policy_evidence_found") else "NOT_FOUND"
    return {"messages": [AIMessage(content=f"Ledger: {ledger}. Policy evidence: {policy}. Manual review required; no automatic approval.")],
            "reconciliation_status": "MANUAL_REVIEW_REQUIRED"}

def create_compiled_swarm_graph():
    workflow = StateGraph(SwarmAgentState)
    workflow.add_node("supervisor", run_supervisor_router)
    workflow.add_node("erp_auditor", erp_auditor_node)
    workflow.add_node("compliance_specialist", compliance_specialist_node)
    workflow.add_node("summary", summarize)
    workflow.set_entry_point("supervisor")
    def route(state: SwarmAgentState) -> Literal["erp_auditor", "compliance_specialist", "summary"]:
        target = state.get("next_node")
        return target if target in ("erp_auditor", "compliance_specialist") else "summary"
    workflow.add_conditional_edges("supervisor", route)
    workflow.add_edge("erp_auditor", "supervisor")
    workflow.add_edge("compliance_specialist", "supervisor")
    workflow.add_edge("summary", END)
    return workflow.compile(checkpointer=MemorySaver())

compiled_swarm = create_compiled_swarm_graph()
