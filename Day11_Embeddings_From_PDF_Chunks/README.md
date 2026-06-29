# 🤖 Day 11 - Embeddings from PDF Chunks | AI + LLMOps 60-Day Journey

Welcome to **Day 11** of my **AI + LLMOps 60-Day Learning Journey**.

In this project, I learned how to generate **embeddings (vector representations)** from PDF document chunks using **LangChain** and **Hugging Face Sentence Transformers**.

This is one of the most important steps in building **Retrieval-Augmented Generation (RAG)** applications.

---

# 🎯 Project Objective

The objective of this project is to:

- Load PDF documents.
- Convert PDF pages into LangChain Document objects.
- Split documents into smaller chunks.
- Generate embeddings for every chunk.
- Understand vector dimensions and semantic representation.
- Prepare embeddings for storage in a vector database.

---

# 🛠 Technologies Used

- Python 3
- LangChain
- LangChain Community
- LangChain HuggingFace
- Sentence Transformers
- PyPDF
- RecursiveCharacterTextSplitter

---

# 📂 Project Structure

```
Day11_Embeddings_From_PDF_Chunks/
│
├── app.py
├── sample.pdf
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

---

# 📚 Project Workflow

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
 Chunked Document Objects
                  │
                  ▼
 HuggingFace Embedding Model
                  │
                  ▼
        Embedding Vectors
```

---

# 🔥 Concepts Covered

- PDF Loading
- Document Objects
- Chunking
- Chunk Overlap
- Embeddings
- Sentence Transformers
- HuggingFace Embeddings
- Vector Representation
- Semantic Search
- Vector Dimensions
- embed_documents()

---

# 💻 Sample Code

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

loader = PyPDFLoader("sample.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunked_documents = text_splitter.split_documents(documents)

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

embeddings = embedding_model.embed_documents(
    [doc.page_content for doc in chunked_documents]
)

print(f"Embedding Dimension: {len(embeddings[0])}")
```

---

# 📈 Learning Outcomes

By completing this project, I learned:

- How embedding models convert text into numerical vectors.
- Why every document chunk generates its own embedding.
- Why embeddings capture semantic meaning instead of keywords.
- Why vector databases store embeddings instead of plain text.
- Why cosine similarity is used for semantic search.
- Difference between keyword search and semantic search.
- Understanding 384-dimensional embedding vectors.

---

# 🚀 Next Step

In **Day 12**, I will store these embeddings inside **ChromaDB** and build a production-style vector database for semantic retrieval.

---

# 👨‍💻 Author

**Vishesh Pachauri**

DevOps Engineer | AWS | Terraform | Kubernetes | Docker | Jenkins | Python | AI | LLMOps

---

# ⭐ AI + LLMOps 60-Day Journey

This repository is part of my AI + LLMOps learning journey where I build one hands-on project every day to master Generative AI, LangChain, Vector Databases, RAG, and LLMOps from beginner to advanced level.

Stay tuned for more exciting projects! 🚀


