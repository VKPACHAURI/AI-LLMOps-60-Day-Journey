import chromadb
from sentence_transformers import SentenceTransformer


# laod embedding model

print("loading embedding model.....")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loading successfully   :")


# create sample documents

documents = [
        "Terraform is an Infrastructure as Code tool.",
        "Docker is a containerization platform.",
        "Kubernetes is used for container orchestration.",
        "Ansible is a configuration management tool.",
        "AWS provides cloud computing services."
        ]

print("\nDocuments Loaded successfully")
print(f"TotalDocuments:  {len(documents)}")


# genrate embeddings

print("\nGenrating Embeddings....")

embeddings = model.encode(documents)

print("Embedding Genrate Successfully...")


# print embedding details 

print("\nEmbedding Details....")

print("=" * 50)

print(f"Total Embeddings: {len(embeddings)}")
print(f"Embedding Dimensions: {len(embeddings[0])}")

print("\nFirst 10 values of first Embeddings.....")

print(embeddings[0][:10])


# we create the chormadb
print("\ncreating Chromadb....")
client = chromadb.PersistentClient(path = "./chroma_db")
print("Chromadb created Successfully")

# create collection

print("\nCreating collection....")
collection = client.get_or_create_collection(name = "ai_documents")

print("collection created successfully...")


# store Documents in chromadb
print("\nStroing Documents in ChroamDB...")
collection.add(
        documents = documents,
        embeddings = embeddings.tolist(),
        ids = [f"doc_{i}" for i in range(len(documents))]
        )
print("Documents stored successfully")


# verify collection 

print("\nCollection Information....")

print("=" * 50)

print(f"Total stored documnets: {collection.count()}")


# asking the user query

query = input("\nAsking Query(type exit to out)...:")

# Genrate query Embeddings 

query_embeddings = model.encode(query)

# search chromadb

results = collection.query(
        query_embeddings = [query_embeddings.tolist()],
        n_results = 2
        )

print("\n Search Results....")
print("=" * 50)

for i, doc in enumerate(results["documents"][0], start = 1):
    print(f"\n Result:{i}")
    print(doc)


for i in range(len(results["documents"][0])):
    print(f"\nResult {i+1}")
    print(f"ID       : {results['ids'][0][i]}")
    print(f"Document : {results['documents'][0][i]}")





