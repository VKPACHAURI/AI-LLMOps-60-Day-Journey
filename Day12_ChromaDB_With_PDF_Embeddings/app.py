from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# ============================================================
# Step 1: Load PDF
# ============================================================

loader = PyPDFLoader("sample.pdf")
documents = loader.load()

print("=" * 60)
print(f"Total Pages: {len(documents)}")
print(f"Type of documents: {type(documents)}")
print("=" * 60)


# ============================================================
# Step 2: Split Documents into Chunks
# ============================================================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunked_documents = text_splitter.split_documents(documents)

print(f"Total Chunks: {len(chunked_documents)}")
print(f"Type of chunked_documents: {type(chunked_documents)}")
print("=" * 60)


# ============================================================
# Step 3: Load Embedding Model
# ============================================================

print("Loading Embedding Model...")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model Loaded Successfully")
print("=" * 60)


# ============================================================
# Step 4: Store Embeddings into ChromaDB
# ============================================================

print("Creating ChromaDB...")

vector_store = Chroma.from_documents(
    documents=chunked_documents,
    embedding=embedding_model,
    persist_directory="chroma_db"
)

print("Embeddings Successfully Stored in ChromaDB")
print("=" * 60)


# ============================================================
# Step 5: Verify Database
# ============================================================

print("Total Chunks Stored in ChromaDB:")
print(vector_store._collection.count())

print("=" * 60)
print("Day 12 Completed Successfully")
print("=" * 60)




