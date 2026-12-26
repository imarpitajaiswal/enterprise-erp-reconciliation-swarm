import asyncio
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

async def main():
    token = os.environ["ERP_DEMO_TOKEN"]
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8000", timeout=60) as client:
        payload = {"invoice_id":"DEMO-001","clearance":"L1","dept":"FINANCE","raw_document_text":"Synthetic invoice for review."}
        assert (await client.post("/api/v1/reconcile-invoice",json=payload)).status_code == 401
        headers = {"X-Demo-Token":token}
        assert (await client.post("/api/v1/reconcile-invoice",json={**payload,"clearance":"L3"},headers=headers)).status_code == 403
        for invoice_id, expected in [("DEMO-001","LEDGER_RECORD_FOUND"),("MISSING-DEMO","LEDGER_RECORD_NOT_FOUND")]:
            response = await client.post("/api/v1/reconcile-invoice",json={**payload,"invoice_id":invoice_id},headers=headers)
            response.raise_for_status()
            result = response.json()
            assert result["reconciliation_state"] == "MANUAL_REVIEW_REQUIRED"
            assert expected in result["resolution_summary"]
        print("Local smoke checks passed")

if __name__ == "__main__":
    asyncio.run(main())
