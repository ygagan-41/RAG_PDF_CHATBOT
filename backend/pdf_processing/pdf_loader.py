from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path: str):
    #this func will load pdf and return doc per page
    try: 
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        if not documents:
            #agr pdf have no content so raise error hoga 
            raise ValueError("the pdf contains no context to be extracted")
        return documents
    except Exception as e:
        raise RuntimeError(f"could not load pdf '{file_path}':{e}") from e