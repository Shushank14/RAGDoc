# ⌬ RAGDoc – AI-Powered Document Intelligence

RAGDoc is an AI-powered PDF question-answering application built using Retrieval-Augmented Generation (RAG).

Users can upload PDF documents and ask questions about their content. The application retrieves relevant information and generates answers using a Large Language Model.

## Features

- PDF document upload
- Automatic text extraction
- Text splitting
- Hugging Face embeddings
- FAISS vector database
- Semantic search
- AI-generated answers
- Page-number-based source references

## Technologies Used

- Python
- Streamlit
- LangChain
- Hugging Face
- FAISS
- Groq API
- GPT-OSS-120B

## How It Works

PDF Upload → Text Extraction → Text Splitting → Embeddings → FAISS → Information Retrieval → LLM → Answer

## How to Run

1. Install Python.
2. Create and activate a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Add your Groq API key to a `.env` file.
5. Run `streamlit run app/main.py`.

## Project Objective

To build an intelligent document assistant that answers questions from uploaded PDF documents using Retrieval-Augmented Generation.