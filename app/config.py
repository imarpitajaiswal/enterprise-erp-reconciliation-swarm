from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    PINECONE_NAMESPACE: str = ""
    PINECONE_API_KEY: str
    PINECONE_INDEX_NAME: str = "erp-compliance"
    DATABASE_URL: str = "sqlite+aiosqlite:///./erp_enterprise.db"
    ENV: str = "development"
    ERP_DEMO_TOKEN: str = ""

    class Config:
        env_file = ".env"

settings = Settings()