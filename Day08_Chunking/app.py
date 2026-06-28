from langchain_text_splitters import RecursiveCharacterTextSplitter


# read the file 

with open ("sample.txt", "r", encoding = "utf=8") as file:
    text = file.read()

# verify the file 

print(text)

# chunking start here

splitter = RecursiveCharacterTextSplitter(
        chunk_size = 200,
        chunk_overlap =50
        )
chunks = splitter.split_text(text)

print(type(chunks))

print(f"Chunking numbers: {len(chunks)}")


for index, chunk in enumerate(chunks, start=1):
    print("=" * 50)
    print(f"chunk {index}")
    print("=" * 50)
    print(chunk)
    print()



