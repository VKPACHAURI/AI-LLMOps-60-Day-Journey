<<<<<<< HEAD
# Day 04 - Web Ingestion with ChromaDB

## Project Overview

This project demonstrates how to build a simple AI Knowledge Base by collecting data directly from online documentation websites, extracting the content using BeautifulSoup, and storing it in ChromaDB for semantic search.

Instead of storing local files, we ingest data from real-world documentation websites such as Terraform, Kubernetes, and Docker.

---

## Architecture

Website URL
↓
Requests
↓
BeautifulSoup
↓
Extract Text
↓
ChromaDB
↓
Embeddings
↓
Semantic Search
↓
Relevant Documents

---

## Technologies Used

- Python
- ChromaDB
- BeautifulSoup4
- Requests
- Vector Embeddings
- Semantic Search

---

## Documentation Sources

- Terraform Documentation
- Kubernetes Documentation
- Docker Documentation

---

## Features

✔ Extract data from online websites

✔ Parse HTML using BeautifulSoup

✔ Store extracted content in ChromaDB

✔ Store source URL as metadata

✔ Perform semantic search

✔ Retrieve relevant documents based on user query

✔ Display source URL of retrieved content

---

## Installation

Clone Repository

```bash
git clone https://github.com/VKPACHAURI/AI-LLMOps-60-Day-Journey.git

cd AI-LLMOps-60-Day-Journey
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

---

## Example Query

```text
Ask Question:

What is Terraform?
```

Example Output

```text
Best Match

Source:
https://developer.hashicorp.com/terraform/docs

Content:
Terraform is an Infrastructure as Code tool...
```

---

## Learning Outcomes

After completing this project, I understood:

- How websites can be used as a data source for AI applications
- How BeautifulSoup extracts useful content from HTML pages
- How ChromaDB stores documents and metadata
- How semantic search works using vector embeddings
- The difference between traditional search and semantic search
- The foundation of Retrieval-Augmented Generation (RAG)

---

## Future Improvements

- Document Chunking
- Persistent ChromaDB Storage
- Ollama Integration
- RAG Pipeline
- LangChain Integration
- Multi-Website Crawling
- PDF Ingestion Support

---

## Project Structure

```text
Day04_Web_Ingestion_ChromaDB/
│
├── app.py
├── requirements.txt
├── README.md
└── chroma_db/
```

---

## Author

Vishesh Pachauri

DevOps Engineer | Cloud Engineer | Learning AI Engineering & LLMOps

---

## 60-Day AI + LLMOps Learning Journey

Day 01 - Embeddings

Day 02 - Cosine Similarity

Day 03 - ChromaDB Fundamentals

Day 04 - Web Ingestion using BeautifulSoup and ChromaDB

More updates coming soon..


=======
# AI-LLMOps-60-Day-Journey

A structured 60-day roadmap for transitioning from DevOps Engineer to AI Engineer / LLMOps Engineer.

## Background

I have 6+ years of experience in:

- AWS
- Kubernetes
- Terraform
- Docker
- Jenkins
- Linux
- Python
- CI/CD

This repository documents my complete AI, RAG, Agents, LangChain, LangGraph, CrewAI and LLMOps learning journey.

---

## Learning Roadmap

### Phase 1: Foundations

- Day 1: Embeddings
- Day 2: Cosine Similarity & Semantic Search
- Day 3: ChromaDB Fundamentals
- Day 4: Store Documents in ChromaDB
- Day 5: Semantic Search Project
- Day 6: RAG Fundamentals

### Phase 2: LangChain

- Prompt Templates
- Output Parsers
- Memory
- Retrievers
- RAG Applications

### Phase 3: Agents

- Tool Calling
- Function Calling
- LangChain Agents
- Multi-Agent Systems

### Phase 4: LLMOps

- LangSmith
- Evaluation
- Monitoring
- Prompt Versioning

### Phase 5: AWS Bedrock

- Bedrock
- Knowledge Bases
- Bedrock Agents
- Bedrock RAG

---

## Repository Structure

```text
AI-LLMOps-60-Day-Journey/
│
├── Day01_Embeddings/
├── Day02_CosineSimilarity/
├── Day03_ChromaDB/
├── README.md
├── requirements.txt<<<<<<< HEAD
(Local README content)
=======
(Remote README content)
>>>>>>> e93e8c9




# day06_chuking_with_overlaping
