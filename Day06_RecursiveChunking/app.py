import chromadb
import requests

from bs4 import BeautifulSoup

from langchain_text_splitters import RecursiveCharacterTextSplitter


#1.websites urls

urls = [
    "https://developer.hashicorp.com/terraform/docs",
    "https://kubernetes.io/docs/home/",
    "https://docs.docker.com/",
    "https://docs.ansible.com/",
    "https://docs.aws.amazon.com/"
]

#2.create text splitter

text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 500,
        chunk_overlap = 100
        )
#3.create cromadb client

client = chromadb.PersistentClient(
        path = "./chroma_db"
        )

try:
    client.delete_collection("devops_docs")
except:
    pass

collection = client.get_or_create_collection(
        name = "devops_docs"
        )

#4. global chunk counter

chunk_id = 1

#5.download and store documents

for url in urls:
    print("=" * 70)
    print(f"downloading : {url}")
    print("=" * 70)

    try:
        response = requests.get(url, timeout = 30)
        response.raise_for_status()

        print("websites download successfully")

        soup = BeautifulSoup(response.text, "html.parser")
        content = soup.get_text(
                separator = " ",
                strip = True
                )

        print("conetent length :" , len(content))


        chunks = text_splitter.split_text(content)

        print("Total chunks  :", len(chunks))


        for index, chunk in enumerate(chunks):
            collection.add(
                    documents = [chunk],
                    ids = [f"chunk_{chunk_id}"],

                    metadatas = [
                        {
                            "source": url,
                            "chunk_number": index + 1
                            }
                        ]
                    )
            chunk_id = chunk_id + 1
        print("stored successfully")



    except Exception as e:
        print("Error :", e)

print("\n")
print("=" * 70)
print("All Websites Stored Successfully")
print("=" * 70)

print("Total document in chromDB  :", collection.count())


# semantic search

while True:

    question = input( "\nasking question (tyep exit to quit)  : ")

    if question.lower() == "exit":
        print("Good Bye....")
        break
    results = collection.query(
            query_texts = [question],
            n_results = 3
            )
    print("\n")
    print("=" * 70)
    print("Retrived Chuks")

    for i in range(len(results["documents"][0])):
        metadata = results["metadatas"][0][i]
        print("\nsource url : ")
        print(metadata [ "source"])
        print("\nChunk Number :", metadata["chunk_number"])

        print("\nChunk Content :\n")

        print(results["documents"][0][i])

        print("\n" + "-" * 70)


                
               




