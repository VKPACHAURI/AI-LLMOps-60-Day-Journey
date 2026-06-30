from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


print("=" * 60)
print("Loading Embedding Model...")
print("=" * 60)

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model Loaded Successfully")
print("=" * 60)

# connecting exitsing chromadb

vector_store = Chroma(
        persist_directory = "../Day12_ChromaDB_With_PDF_Embeddings/chroma_db",
        embedding_function = embedding_model
        )
print("Connected to te chromadb successfully")
print("=" * 60)

#semantically searc
query = input("ask question (type exit to out)...")
results = vector_store.similarity_search(
        query = query,
        k=2
        )
print(results)



