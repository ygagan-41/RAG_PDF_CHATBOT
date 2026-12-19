from langchain_ollama import OllamaEmbeddings
from config.config import OLLAMA_BASE_URL, EMBEDDING_MODEL

def get_embeddings():
    return OllamaEmbeddings(
        model = EMBEDDING_MODEL,
        base_url= OLLAMA_BASE_URL,
    )