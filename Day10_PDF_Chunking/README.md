# 📄 Day 10 - PDF Chunking | AI + LLMOps 60-Day Journey

Welcome to **Day 10** of my **AI + LLMOps 60-Day Learning Journey**.

In this project, I combined the concepts learned in **Day 08 (Chunking)** and **Day 09 (Document Loaders)** to build a PDF preprocessing pipeline using LangChain.

---

## 🎯 Project Objective

The goal of this project is to:

- Load PDF documents using PyPDFLoader.
- Convert PDF pages into LangChain Document objects.
- Split large documents into smaller chunks.
- Preserve metadata such as page number and source file.
- Prepare documents for embedding generation in the next stage of a RAG pipeline.

---

## 🛠 Technologies Used

- Python 3
- LangChain
- LangChain Community
- LangChain Text Splitters
- PyPDF

---

## 📂 Project Structure

```
Day10_PDF_Chunking/
│
├── app.py
├── sample.pdf
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

---

## 📚 Workflow

```
                 PDF
                  │
                  ▼
          PyPDFLoader
                  │
                  ▼
     List[Document Objects]
                  │
                  ▼
 RecursiveCharacterTextSplitter
                  │
                  ▼
 List[Chunked Document Objects]
```

---

## 🔥 Concepts Covered

- PyPDFLoader
- Document Objects
- page_content
- metadata
- RecursiveCharacterTextSplitter
- chunk_size
- chunk_overlap
- split_documents()
- PDF preprocessing for RAG
- Metadata preservation

---

## 💻 Sample Code

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("sample.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunked_documents = text_splitter.split_documents(documents)

print(f"Total Pages: {len(documents)}")
print(f"Total Chunks: {len(chunked_documents)}")
```

---

## 📈 Learning Outcome

By completing this project, I learned:

- Difference between loading text files and PDF files.
- Difference between split_text() and split_documents().
- Why LangChain uses Document objects.
- How metadata is preserved during chunking.
- Why chunking is required before generating embeddings.
- How PDF preprocessing works in production RAG systems.

---

## 🚀 Next Step

In **Day 11**, I will generate embeddings for these chunked documents and store them inside a vector database to build the foundation of a Retrieval-Augmented Generation (RAG) pipeline.

---

## 👨‍💻 Author

**Vishesh Pachauri**

DevOps Engineer | AWS | Terraform | Kubernetes | Docker | Jenkins | Python | AI | LLMOps

---

## ⭐ AI + LLMOps 60-Day Journey

This repository is part of my daily learning challenge where I build AI and LLMOps projects from beginner to advanced level.

Stay tuned for upcoming projects! 🚀


