'''
import chromadb
import os 
from bs4 import BeautifulSoup

# create the cromadb

client = chromadb.PersistentClient(
        path = "./chroma_db"
        )

# collection

collection = client.get_or_create_collection(
        name = "devops_docs"
        )

# url

url = "https://developer.hashicorp.com/terraform/docs"

# download document from the url

response = requests.get(url, timeout =30)

print("website downlaid successfully")

# extarct text

soup = Beautifulsoup(
        response.text,
        "html.parser"
        )
# extarct content

content = soup.get_text(
        seprator = " ",
        strip =True
        )
print("content Length:", len(content))


#chunk function 

def chunk_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)

        return chunks

# create chunk

chunks = chunk_text(content)

print("Total Chunks:",  len(chunks))


# stroe chunk in chromadb

print("/nStoring chunks in chromadb..../n")

for index, chunk in enumerate(chunks):
    collection.add(
            documents = [chunk],
            ids = [f"chunk_{index+1}"],

            metadats = [
                {
                    "source": url,
                    "chunk_number ": index + 1
                    }
                ]
            )
print("all chunks are stroed successfully in chromadb")


# verify

print("/n Collection Count: ", collection.count())

# semantic search 

while True:
    print()
    query = input("ask to question(type  exit to  quit): ")

    if query.lower() == "exit":
        break

    results = collection.query(
            query_texts = [query],
            n_results = 2
            )

    print("                  Retrived chunks:         ")

    for i in range(len(results["documents"][0])):
        print("chunk number : ", results["metadatas"][0][i]["chunk_number"])

        print()

        print(results["documents"][0][i][:600])

        print()

        print("script is working successfully ")


'''

##############################################Fresh script here##################
import chromadb
import requests
from bs4 import BeautifulSoup

# -------------------------------------
# Create Persistent ChromaDB Client
# -------------------------------------

client = chromadb.PersistentClient(
    path="./chroma_db"
)

# -------------------------------------
# Create Collection
# -------------------------------------

collection = client.get_or_create_collection(
    name="devops_docs"
)

# -------------------------------------
# Website URL
# -------------------------------------

url = "https://developer.hashicorp.com/terraform/docs"

# -------------------------------------
# Download Website
# -------------------------------------

print("Downloading Website...")

response = requests.get(
    url,
    timeout=30
)

response.raise_for_status()

print("Website Downloaded Successfully")

# -------------------------------------
# Parse HTML
# -------------------------------------

print("Extracting Content...")

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

content = soup.get_text(
    separator=" ",
    strip=True
)

print("Content Length :", len(content))

# -------------------------------------
# Chunk Function
# -------------------------------------

def chunk_text(text, chunk_size=500):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunk = text[i:i + chunk_size]

        chunks.append(chunk)

    return chunks

# -------------------------------------
# Create Chunks
# -------------------------------------

chunks = chunk_text(content)

print("Total Chunks :", len(chunks))

# -------------------------------------
# Store Chunks in ChromaDB
# -------------------------------------

print("\nStoring Chunks...\n")

for index, chunk in enumerate(chunks):

    collection.add(

        documents=[chunk],

        ids=[f"chunk_{index+1}"],

        metadatas=[

            {
                "source": url,
                "chunk_number": index + 1
            }

        ]

    )

print("All Chunks Stored Successfully")

# -------------------------------------
# Verify
# -------------------------------------

print("\nCollection Count :", collection.count())

# -------------------------------------
# Semantic Search
# -------------------------------------

while True:

    print()

    query = input("Ask Question (type exit to quit): ")

    if query.lower() == "exit":
        break

    results = collection.query(

        query_texts=[query],

        n_results=2

    )

    print("\n==============================")

    print("Retrieved Chunks")

    print("==============================\n")

    for i in range(len(results["documents"][0])):

        print("Chunk Number :",
              results["metadatas"][0][i]["chunk_number"])

        print()

        print(results["documents"][0][i][:600])

        print()

        print("------------------------------")

































