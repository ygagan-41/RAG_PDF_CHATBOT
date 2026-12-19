import streamlit as st

from backend.pdf_processing.pdf_loader import load_pdf
from backend.pdf_processing.text_splliter import split_documents
from backend.vector_database.vector_store import create_vector_store
from backend.chatbots.chatbot import answer_question
from backend.utils.utils import save_uploaded_file

st.set_page_config(
    page_title="RAG PDF Chatbot",
    page_icon="📚", 
    layout="wide")

st.title("📚 RAG PDF Chatbot")

st.caption("Upload PDF documents and ask questions grounded in their content.")

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "uploaded_names" not in st.session_state:
    st.session_state.uploaded_names = []

with st.sidebar:
    st.header("Document upload")
    uploaded_files = st.file_uploader(
        "Choose one or more PDF files",
        type=["pdf"],
        accept_multiple_files=True,
    )
    if st.button("Process PDFs", type="primary", disabled=not uploaded_files):
        try:
            all_documents = []
            names = []
            progress = st.progress(0, text="Preparing documents...")
            for index, uploaded_file in enumerate(uploaded_files):
                if uploaded_file.type != "application/pdf" and not uploaded_file.name.lower().endswith(".pdf"):
                    st.warning(f"Skipped {uploaded_file.name}: not a PDF.")
                    continue
                file_path = save_uploaded_file(uploaded_file)
                docs = load_pdf(file_path)
                all_documents.extend(docs)
                names.append(uploaded_file.name)
                progress.progress((index + 1) / len(uploaded_files),
                                  text=f"Loaded {uploaded_file.name}")

            chunks = split_documents(all_documents)
            st.session_state.vector_store = create_vector_store(chunks)
            st.session_state.messages = []
            st.session_state.uploaded_names = names
            progress.empty()
            st.success(f"Processed {len(names)} PDF(s) into {len(chunks)} chunks.")
        except Exception as exc:
            st.error(f"Could not process the PDF(s): {exc}")

    if st.session_state.uploaded_names:
        st.markdown("**Currently indexed:**")
        for name in st.session_state.uploaded_names:
            st.write(f"📄 {name}")
        if st.button("Clear documents and chat"):
            st.session_state.vector_store = None
            st.session_state.messages = []
            st.session_state.uploaded_names = []
            st.rerun()

if st.session_state.vector_store is None:
    st.info("Upload one or more PDFs in the sidebar, then click **Process PDFs**.")
    st.stop()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                for source in message["sources"]:
                    page = f"Page {source['page']}" if source["page"] else "Page unknown"
                    st.markdown(f"**{source['file']} — {page}**")
                    st.caption(source["preview"])

question = st.chat_input("Ask a question about your PDF...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching the PDF and generating an answer..."):
            try:
                result = answer_question(st.session_state.vector_store, question)
                st.markdown(result["answer"])
                if result["sources"]:
                    with st.expander("Sources"):
                        for source in result["sources"]:
                            page = f"Page {source['page']}" if source["page"] else "Page unknown"
                            st.markdown(f"**{source['file']} — {page}**")
                            st.caption(source["preview"])
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"],
                })
            except Exception as exc:
                error_message = f"Something went wrong: {exc}"
                st.error(error_message)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": [],
                })
