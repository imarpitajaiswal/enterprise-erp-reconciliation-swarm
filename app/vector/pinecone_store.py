import asyncio
from pinecone import Pinecone
from langchain_pinecone import PineconeEmbeddings
from app.config import settings

class SecureVectorStoreManager:
    def __init__(self):
        self.pc = Pinecone(api_key=settings.PINECONE_API_KEY)
        self.index = self.pc.Index(settings.PINECONE_INDEX_NAME)
        self.embeddings = PineconeEmbeddings(model="multilingual-e5-large",
                                             pinecone_api_key=settings.PINECONE_API_KEY)

    async def secure_query_policies(self, query: str, clearance_level: str, department: str, top_k: int = 3):
        if clearance_level != "L1" or department != "FINANCE":
            raise ValueError("Unsupported demo scope")
        vector = await self.embeddings.aembed_query(query)
        results = await asyncio.to_thread(self.index.query, vector=vector, top_k=top_k, namespace=settings.PINECONE_NAMESPACE,
            filter={"clearance_required": {"$eq": "L1"}, "department": {"$in": ["FINANCE", "GLOBAL"]}},
            include_metadata=True)
        return "\n\n".join(m.get("metadata", {}).get("text", "") for m in results.get("matches", []))
