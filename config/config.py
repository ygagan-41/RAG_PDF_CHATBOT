import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
CHAT_MODEL = os.getenv("CHAT_MODEL", "openai/gpt-oss-120b")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL","http://localhost:11434")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "nomic-embed-text:latest")

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE","1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP","200"))
RETRIEVER_K = int(os.getenv("RETRIEVER_K","4"))

UPLOAD_K = "data/uploaded_pdfs"
VECTOR_DB_DIR = "vector_db"