# Day 3 - ChromaDB Fundamentals

## What is ChromaDB?

ChromaDB is an open-source vector database used to store embeddings and perform similarity searches.

---

## Why ChromaDB?

Traditional databases are optimized for structured data.

Vector databases are optimized for similarity search.

---

## Components

### Collection

Logical container for documents.

Example:

devops_docs

---

### Documents

Actual text data.

Example:

Terraform is Infrastructure as Code

---

### Embeddings

Vector representation of text.

Example:

[0.34, 0.56, 0.89]

---

### Metadata

Additional information.

Example:

{
  "file_name":"terraform.pdf"
}

---

### IDs

Unique identifiers.

Example:

1
2
3

---

## ChromaDB Flow

Documents
↓
Embeddings
↓
Store in ChromaDB
↓
Query
↓
Similarity Search
↓
Relevant Results

---

## Important Learning

ChromaDB retrieves relevant documents.

LLMs generate answers.

---

## Interview Question

Q: Why do we need an LLM if we already have ChromaDB?

A: ChromaDB retrieves relevant documents, while LLMs reason over the retrieved context and generate human-readable responses.
