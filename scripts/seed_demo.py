import asyncio
from app.database import AsyncSessionLocal, EnterpriseInvoiceRecord, init_enterprise_db_schema

async def seed():
    await init_enterprise_db_schema()
    async with AsyncSessionLocal() as db:
        if not await db.get(EnterpriseInvoiceRecord, "DEMO-001"):
            db.add(EnterpriseInvoiceRecord(invoice_id="DEMO-001", vendor_name="Synthetic Vendor", recorded_amount=45000, currency="INR"))
            await db.commit()

if __name__ == "__main__":
    asyncio.run(seed())
