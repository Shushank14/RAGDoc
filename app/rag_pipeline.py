import hashlib
import streamlit as st

from app.pdf_loader import load_pdf
from app.text_splitter import split_text
from app.embeddings import create_embeddings
from app.vector_store import create_vector_store
from app.llm import generate_answer


@st.cache_resource
def build_vector_database(pdf_path, file_hash):

    documents = load_pdf(pdf_path)

    chunks = split_text(documents)

    embeddings = create_embeddings()

    vector_database = create_vector_store(
        chunks,
        embeddings
    )

    return vector_database


def ask_question(question, pdf_path):

    with open(pdf_path, "rb") as file:
        file_hash = hashlib.sha256(file.read()).hexdigest()

    vector_database = build_vector_database(
        pdf_path,
        file_hash
    )

    results = vector_database.max_marginal_relevance_search(
        question,
        k=10,
        fetch_k=30,
        lambda_mult=0.5
    )

    if not results:
        raise ValueError("No relevant information found.")

    context = "\n\n".join(
        f"[Page {document.metadata.get('page', 'Unknown')}]\n"
        f"{document.page_content}"
        for document in results
    )

    answer = generate_answer(
        question,
        context
    )

    sources = []

    for document in results:

        sources.append({
            "content": document.page_content,
            "page": document.metadata.get("page", "Unknown")
        })

    return answer, sources