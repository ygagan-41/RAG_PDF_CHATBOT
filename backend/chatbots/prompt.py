from langchain_core.prompts import ChatPromptTemplate

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are a helpful assistant that answers questions about uploaded PDF documents.
Use only the information in the supplied context.
If the context does not contain the answer, say:
"I couldn't find that information in the uploaded document."
Do not invent facts, page numbers, or citations.
Keep the answer clear and direct.

Context:
{context}"""),
("human","{question}"),
])