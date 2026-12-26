import os
import unittest
from unittest.mock import patch, AsyncMock
os.environ.update({"GROQ_API_KEY":"synthetic-test-only", "PINECONE_API_KEY":"synthetic-test-only",
                   "ERP_DEMO_TOKEN":"synthetic-test-only-"+"x"*32, "DATABASE_URL":"sqlite+aiosqlite:///:memory:"})
from fastapi.testclient import TestClient
from app.main import app
from app.agents import nodes
from app.database import AsyncSessionLocal, EnterpriseInvoiceRecord

async def seed():
    async with AsyncSessionLocal() as db:
        db.add(EnterpriseInvoiceRecord(invoice_id="TEST-001",vendor_name="Synthetic",recorded_amount=100,currency="INR"))
        await db.commit()

class ReconciliationTests(unittest.TestCase):
    def test_review(self):
        payload={"invoice_id":"TEST-001","clearance":"L1","dept":"FINANCE","raw_document_text":"Test invoice"}
        headers={"X-Demo-Token":os.environ["ERP_DEMO_TOKEN"]}
        with patch.object(nodes,"SecureVectorStoreManager") as manager:
            manager.return_value.secure_query_policies=AsyncMock(return_value="")
            with TestClient(app) as client:
                client.portal.call(seed)
                self.assertEqual(client.post("/api/v1/reconcile-invoice",json=payload).status_code,401)
                self.assertEqual(client.post("/api/v1/reconcile-invoice",json={**payload,"clearance":"L3"},headers=headers).status_code,403)
                for invoice, expected in [("TEST-001","LEDGER_RECORD_FOUND"),("MISSING","LEDGER_RECORD_NOT_FOUND")]:
                    response=client.post("/api/v1/reconcile-invoice",json={**payload,"invoice_id":invoice},headers=headers)
                    self.assertEqual(response.status_code,200,response.text)
                    result=response.json()
                    self.assertIn(expected,result["resolution_summary"])
                    self.assertEqual(result["reconciliation_state"],"MANUAL_REVIEW_REQUIRED")
                self.assertEqual(manager.return_value.secure_query_policies.await_count,2)

if __name__ == "__main__":
    unittest.main()
