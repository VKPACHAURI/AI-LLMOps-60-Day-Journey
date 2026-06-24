import chromadb

client = chromadb.Client()

collection = client.create_collection(
         name = "devops_docs"
         )

print("collection created successfully")

print(collection.name)

# added multiple documents in same script 


collection.add (
        documents = [
            "Terraform is infrastructure as a code",
            "kubernets is manages conatinerized application",
            "docker is the conataine cretring tool"
            ],
        metadatas = [
                    {"file_name":"terraform_notes.pdf"},
                    {"file_name":"kubernetes_notes.pdf"},
                    {"file_name":"docker_notes.pdf"}
        ],


        ids =["1","2","3"]
        )

print("document added")

results = collection.get()

print(results["metadatas"])

all_docs = collection.get()
print(all_docs)

## query from chromadb

results = collection.query(
        query_texts = [
            "what is the kubernets"
            ],
        n_results = 2
        )

print(results)

print(collection.count())


