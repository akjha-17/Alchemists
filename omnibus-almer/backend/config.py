import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    NEO4J_URI: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER: str = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD: str = os.getenv("NEO4J_PASSWORD", "omnibus2026")
    OPA_URL: str = os.getenv("OPA_URL", "http://localhost:8181")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    ADO_ORG_URL: str = os.getenv("ADO_ORG_URL", "https://dev.azure.com/omnibus-demo")
    ADO_PAT: str = os.getenv("ADO_PAT", "")
    ADO_PROJECT: str = os.getenv("ADO_PROJECT", "OmnibusDemo")


settings = Settings()
