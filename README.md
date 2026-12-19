# RAG PDF Chatbot

A Retrieval-Augmented Generation (RAG) application that lets users upload PDF documents and ask questions about their contents. The chatbot retrieves relevant passages from the uploaded documents and uses them as context to generate answers, with source pages displayed alongside the response.

## Application Interface

The screenshot below shows the Streamlit interface, including PDF upload, document indexing, chat, and retrieved source passages.

![RAG PDF Chatbot interface](assets/rag-pdf-chatbot-interface.webp)

## Features

- Upload one or more PDF documents through the Streamlit interface.
- Extract text and split documents into smaller chunks for retrieval.
- Generate embeddings for document chunks.
- Store and search document embeddings using a vector database.
- Ask questions in a conversational chat interface.
- Generate answers using retrieved document context.
- Display retrieved source excerpts and their PDF page numbers.
- View indexed documents and clear the current documents and chat.

## Project Structure

```text
rag-pdf-chatbot/
│
├── backend/
│   ├── chatbots/
│   │   ├── chatbot.py
│   │   └── prompt.py
│   ├── embeddings/
│   │   └── embeddings.py
│   ├── pdf_processing/
│   │   ├── pdf_loader.py
│   │   └── text_splitter.py
│   ├── utils/
│   │   └── utils.py
│   └── vector_database/
│       ├── retriever.py
│       └── vector_store.py
│
├── config/
│   └── config.py
│
├── frontend/
│   └── app/
│       └── main1.py
│
├── data/
│   └── uploaded_pdfs/
│
├── .env
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## Tech Stack

- **Python** — application logic
- **Streamlit** — user interface
- **LangChain** — document processing and RAG workflow
- **PyPDFLoader** — PDF text extraction
- **Text splitters** — splitting extracted text into chunks
- **Embeddings** — converting text chunks into vectors
- **FAISS** — vector storage and similarity search
- **Groq** — LLM inference for generating responses

## How It Works

1. **Upload:** The user uploads one or more PDF files in the Streamlit sidebar.
2. **Load:** The PDF loader extracts text and metadata, including page information.
3. **Split:** The extracted text is divided into smaller, overlapping chunks.
4. **Embed:** An embedding model converts each chunk into a vector representation.
5. **Store and retrieve:** The vectors are stored in FAISS. When a question is submitted, the retriever finds the most relevant chunks.
6. **Generate:** The retrieved chunks and the user's question are passed to the chat model as context.
7. **Show sources:** The interface displays the answer and relevant source excerpts with page numbers.

