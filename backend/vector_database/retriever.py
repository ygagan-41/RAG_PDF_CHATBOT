from config.config import RETRIEVER_K

def get_retriever(vector_store):
    return vector_store.as_retriever(
        search_type = "similarity",
        search_kwargs = {"k":RETRIEVER_K},
    )

def retrieve_documents(retriever, question:str):
    return retriever.invoke(question)