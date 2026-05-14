# Layout-Aware Research Paper RAG System

A Layout-Aware Retrieval-Augmented Generation (RAG) system for research paper question answering using:

- PyMuPDF
- OCR
- Semantic Chunking
- FAISS Vector Database
- Azure OpenAI GPT
- Streamlit

This project enables users to ask questions about research papers and receive grounded answers with retrieved source chunks and related page images.

---

# Features

- PDF parsing using PyMuPDF
- Header and footer removal
- OCR-enhanced figure understanding
- Semantic chunking
- FAISS vector similarity search
- Azure OpenAI GPT integration
- Streamlit-based interactive UI
- Source-grounded responses
- Figure-aware retrieval

---

# Project Architecture

User Question
↓
Retriever (FAISS)
↓
Relevant Chunks
↓
Prompt Construction
↓
Azure OpenAI GPT
↓
Grounded Answer Generation

---

# Folder Structure

```bash
pdf_rag/
│
├── data/
│   └── bert.pdf
│
├── front_end/
│   ├── app.py
│   ├── ingestion.py
│   ├── retriever.py
│   ├── utils.py
│   ├── requirements.txt
│   ├── .gitignore
│   └── .env