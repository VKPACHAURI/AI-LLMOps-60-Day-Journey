# Day 12 - Store PDF Embeddings in ChromaDB

## 📌 Objective

The objective of this project is to learn how to store PDF document embeddings into ChromaDB using LangChain and HuggingFace Embeddings.

This project covers the complete workflow from loading a PDF document to creating a persistent vector database.

---

## Architecture

PDF
↓
PyPDFLoader
↓
Document Objects
↓
Recursive Character Text Splitter
↓
Chunked Documents
↓
HuggingFace Embedding Model
↓
Embedding Vectors
↓
ChromaDB (Persistent Vector Database)

---

## Technologies Used

- Python 3.x
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Sentence Transformers
- PyPDF
- VS Code
- Ubuntu EC2

---

## Project Structure

Day12_ChromaDB_With_PDF_Embeddings/

├── app.py
├── sample.pdf
├── requirements.txt
├── README.md
├── .gitignore
└── chroma_db/

---

## Workflow

Step 1
Load PDF using PyPDFLoader

↓

Step 2
Convert PDF pages into LangChain Document objects

↓

Step 3
Split documents into smaller chunks

↓

Step 4
Load HuggingFace Embedding Model

↓

Step 5
Generate Embeddings

↓

Step 6
Store Embeddings, Original Text and Metadata into ChromaDB

---

## What I Learned

- What is a Vector Database
- Why ChromaDB is used in RAG
- How embeddings are stored
- Difference between text and embeddings
- Difference between Documents and Chunked Documents
- Why chunking improves semantic search
- How LangChain integrates with ChromaDB
- How persistent vector databases work

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create Virtual Environment

```bash
python3 -m venv venv
```

Activate Environment

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python app.py
```

---

## Expected Output

- PDF Loaded Successfully
- Documents Created
- Documents Chunked
- Embedding Model Loaded
- Embeddings Generated
- ChromaDB Created
- Embeddings Stored Successfully

---

## Future Improvements

- Similarity Search
- Retriever
- RAG Pipeline
- Question Answering using LLM
- Multiple PDF Support
- PDF from URL
- AWS S3 Integration
- Website Loader

---

## Author

**Vishesh Pachauri**

Learning AI Engineering | LangChain | RAG | Vector Databases | LLMOps | Generative AI





