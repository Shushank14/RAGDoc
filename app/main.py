import os
import streamlit as st

from app.rag_pipeline import ask_question


st.set_page_config(
    page_title="RAGDoc | Document Intelligence",
    page_icon="⌬",
    layout="centered"
)

st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    .main-title {
        font-size: 42px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 16px;
        color: #888888;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 20px;
        font-weight: 700;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">⌬ RAGDoc</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Document Intelligence</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("### 📄 Upload your document")

st.write(
    "Upload a PDF and ask questions. "
    "RAGDoc will find relevant information and generate answers."
)

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)


if uploaded_file is not None:

    os.makedirs("documents", exist_ok=True)

    pdf_path = os.path.join(
        "documents",
        os.path.basename(uploaded_file.name)
    )

    with open(pdf_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success(f"Successfully uploaded: {uploaded_file.name}")

    st.divider()

    st.markdown("### 💬 Ask your document")

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What are the applications of NLP?"
    )

    if st.button("⌬ Generate Answer", type="primary",
                 use_container_width=True):

        if question.strip():

            try:

                with st.spinner("Analyzing document and generating answer..."):

                    answer, sources = ask_question(
                        question,
                        pdf_path
                    )

                st.divider()

                st.markdown("### ✨ Answer")

                st.markdown(answer)

                st.divider()

                st.markdown("### 📚 Reference Sources")

                for index, source in enumerate(
                    sources,
                    start=1
                ):

                    with st.expander(
                        f"Source {index} · Page {source['page']}"
                    ):

                        st.write(source["content"])

            except Exception as error:

                st.error(f"Something went wrong: {error}")

        else:

            st.warning("Please enter a question.")