from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.output_parsers import StrOutputParser
from backend.chatbots.prompt import rag_prompt
from backend.vector_database.retriever import get_retriever, retrieve_documents
from config.config import OLLAMA_BASE_URL, CHAT_MODEL
from langchain_groq import ChatGroq

def get_llm():
    return ChatGroq(
        model=CHAT_MODEL,
        temperature=0
    )

def format_context(documents):
    parts = []
    for doc in documents:
        page = doc.metadata.get("page")
        source = doc.metadata.get("source","uploaded PDF")
        page_label = f"Page {page+1}" if isinstance(page, int) else "page unknown"
        parts.append(f"[{page_label} | {source}] \n {doc.page_content}")
    return "\n\n---\n\n".join(parts)

def answer_question(vector_store, question: str):
    question = question.strip()
    if not question:
        raise ValueError("please enter a question.")

    retriever = get_retriever(vector_store)
    source_documents = retrieve_documents(retriever, question)

    if not source_documents:
        return {
             "answer": "I couldn't find relevant information in the uploaded document.",
            "sources": [],
        }

    chain = rag_prompt | get_llm() | StrOutputParser()
    answer = chain.invoke({
        "context":format_context(source_documents),
        "question": question,
    })

    #keep unqiue page reference for display
    sources = []
    seen = set()
    for doc in source_documents:
        page = doc.metadata.get("page")
        source = doc.metadata.get("source","uploaded PDF")
        key = (source, page)

        if key not in seen:
            seen.add(key)
            sources.append({
                "file": source.split("/")[-1].split("\\")[-1],
                "page": page + 1 if isinstance(page, int) else None,
                "preview": doc.page_content[:250].strip(),
            })
    return {"answer": answer, "sources":sources}