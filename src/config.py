import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_BASE_URL = os.getenv("GITHUB_BASE_URL", "https://models.inference.ai.azure.com")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", GITHUB_BASE_URL)
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
DATA_DIR = os.getenv("DATA_DIR", "data")
CHROMA_DIR = os.getenv("CHROMA_DIR", "chroma_db")


def validate_env() -> None:
    if not GITHUB_TOKEN or GITHUB_TOKEN == "tu_token_de_github":
        raise EnvironmentError(
            "Falta configurar GITHUB_TOKEN. Copia .env.example como .env y agrega tu token."
        )
