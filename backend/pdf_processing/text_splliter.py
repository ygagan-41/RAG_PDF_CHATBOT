from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.config import CHUNK_OVERLAP, CHUNK_SIZE

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = CHUNK_SIZE,
        chunk_overlap = CHUNK_OVERLAP,
        add_start_index = True
    )
    return splitter.split_documents(documents)