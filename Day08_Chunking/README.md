# Day 08 - Chunking and Chunk Overlap | AI + LLMOps 60-Day Journey

## 📖 Project Overview

This project demonstrates one of the most important concepts in Retrieval-Augmented Generation (RAG): **Chunking** and **Chunk Overlap**.

Instead of storing an entire document as a single embedding, documents are divided into smaller chunks before generating embeddings. Chunk overlap preserves context between consecutive chunks, improving semantic search and retrieval accuracy.

This project uses LangChain's `RecursiveCharacterTextSplitter` to split a text document into meaningful chunks.

---

## 🎯 Learning Objectives

- Understand what Chunking is.
- Learn why Chunking is required in RAG.
- Understand Chunk Overlap.
- Learn how RecursiveCharacterTextSplitter works.
- Split a text file into meaningful chunks.
- Analyze chunk size and chunk overlap.

---

## 🛠 Technologies Used

- Python 3
- LangChain Text Splitters

---

## 📁 Project Structure

```
Day08_Chunking/
│
├── app.py
├── sample.txt
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙ Installation

### Clone the Repository

```bash
git clone https://github.com/VKPACHAURI/AI-LLMOps-60-Day-Journey.git
```

### Navigate to the Project

```bash
cd AI-LLMOps-60-Day-Journey/Day08_Chunking
```

### Create Virtual Environment

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Run the Project

```bash
python app.py
```

---

## 🔄 Workflow

```
Text File
      │
      ▼
Read Document
      │
      ▼
RecursiveCharacterTextSplitter
      │
      ▼
Chunking
      │
      ▼
Chunk Overlap
      │
      ▼
Display Chunks
```

---

## 🧠 Key Concepts Learned

- Chunking
- Chunk Overlap
- RecursiveCharacterTextSplitter
- Character-based Splitting
- Context Preservation
- Semantic Search Optimization

---

## 📌 Sample Output

```
<class 'list'>

Total Chunks: 8

Chunk 1
----------------------------------------

Docker is an open-source containerization platform...

Chunk 2
----------------------------------------

Containers ensure consistency across different environments...
```

---

## 🚀 Future Improvements

- Load PDF documents
- Apply Chunking on PDFs
- Generate Embeddings
- Store Chunks in ChromaDB
- Build a complete RAG pipeline

---

## 📚 Part of

This project is part of my **60-Day AI + LLMOps Journey**, where I am learning AI Engineering, RAG, LangChain, LangGraph, LLMOps, AWS Bedrock, and AI Agents through hands-on projects.

⭐ If you found this project useful, consider giving the repository a Star


!




