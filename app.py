'''
import chromadb

client = chromadb.Client()

# create collection

collection = client.get_or_create_collection(
        name = "devops_docs"
        )

## read the files 

with open ("docs/terraform.txt", "r") as f:
    terraform_content = f.read()

with open ("docs/kubernets.txt", "r") as f:
    kubenetes_content = f.read()


with open ("docs/docker.txt", "r") as f:
    docker_content = f.read()

# stroe coneten in chromadb

collection.add(
        documents = [
            terraform_content,
            kubernets_content,
            docker_content
            ],
        metadatas = [
            {"file_name":"terraform.txt"},
            {"file_name":"kubernetes.txt"},
            {"file_name":"docker.txt"}
            ],
        ids = ["1","2","3"]

print("document added successfully")

print("\nTotal Document")
print(collection.count())


print("\n All Docuemnts")
print(collection.get())




# create th query to fatch te data from the cromadb

results = collection.query(
    query_texts = ["what is the terrform"],
    n_results = 1
    )

print("\n Query result")

print(results)
##############################
import chromadb

# Create ChromaDB client
client = chromadb.Client()

# Create Collection
collection = client.get_or_create_collection(
    name="devops_docs"
)

# Read Terraform File
with open("docs/terraform.txt", "r") as f:
    terraform_content = f.read()

# Read Kubernetes File
with open("docs/kubernetes.txt", "r") as f:
    kubernetes_content = f.read()

# Read Docker File
with open("docs/docker.txt", "r") as f:
    docker_content = f.read()

# Store content in ChromaDB
collection.add(
    documents=[
        terraform_content,
        kubernetes_content,
        docker_content
    ],
    metadatas=[
        {"file_name": "terraform.txt"},
        {"file_name": "kubernetes.txt"},
        {"file_name": "docker.txt"}
    ],
    ids=["1", "2", "3"]
)

print("Documents Added Successfully")

print("\nTotal Documents:")
print(collection.count())

print("\nAll Documents:")
print(collection.get())

# Query
results = collection.query(
    query_texts=["What is Kubernetes"
                 "what is the terraform"],
    n_results=2
)

print("\nQuery Results:")
print(results)


'''

############################################################################
# this is the complet script to fatch the data from website and store data in cromadb and sementically
import chromadb
import requests
from bs4 import BeautifulSoup


# -----------------------------
# Create ChromaDB Client
# -----------------------------
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# -----------------------------
# Create Collection
# -----------------------------
collection = client.get_or_create_collection(
    name="devops_docs"
)

# -----------------------------
# Documentation URLs
# -----------------------------
urls = [
    "https://developer.hashicorp.com/terraform/docs",
    "https://kubernetes.io/docs/home/",
    "https://docs.docker.com/"
]

# -----------------------------
# Read Website Content
# -----------------------------
for index, url in enumerate(urls, start=1):

    print(f"\nReading: {url}")

    try:

        response = requests.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Extract text
        content = soup.get_text(
            separator=" ",
            strip=True
        )

        # Skip empty pages
        if len(content) < 100:
            print("Very little content found")
            continue

        # Store in ChromaDB
        collection.add(
            documents=[content],
            metadatas=[
                {
                    "source": url
                }
            ],
            ids=[str(index)]
        )

        print("Stored Successfully")

    except Exception as e:

        print(
            f"Error processing {url}"
        )

        print(e)

# -----------------------------
# Verify Storage
# -----------------------------
print("\n")
print("=" * 50)
print("Total Documents")
print("=" * 50)

print(collection.count())

print("\n")

all_docs = collection.get()

print("=" * 50)
print("Metadata")
print("=" * 50)

for metadata in all_docs["metadatas"]:
    print(metadata)

# -----------------------------
# Query
# -----------------------------
while True:

    query = input(
        "\nAsk Question (type exit to quit): "
    )

    if query.lower() == "exit":
        break

    results = collection.query(
        query_texts=[query],
        n_results=1
    )

    print("\n")
    print("=" * 50)
    print("Best Match")
    print("=" * 50)

    print(
        "Source:",
        results["metadatas"][0][0]["source"]
    )

    print("\nContent:\n")

    print(
        results["documents"][0][0][:1000]
    )

    print("\n")


