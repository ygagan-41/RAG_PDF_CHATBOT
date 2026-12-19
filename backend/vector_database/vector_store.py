from langchain_community.vectorstores import FAISS
from backend.embeddings.embeddings import get_embeddings
from config.config import VECTOR_DB_DIR

def create_vector_store(chunks):
    if not chunks:
        raise ValueError("No text chunks has been generated")
    return FAISS.from_documents(chunks, get_embeddings())

def save_vector_store(vector_store, path=VECTOR_DB_DIR):
    vector_store.save_local(path)

def load_vector_store(path=VECTOR_DB_DIR):
    return FAISS.load_local(
        path,
        get_embeddings(),
        allow_dangerous_deserialization=True
    )