from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("sample.pdf")
documents = loader.load()

print(f"Total Pages: {len(documents)}")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunked_documents = text_splitter.split_documents(documents)

print(f"Total Chunks: {len(chunked_documents)}")
print(type(chunked_documents))
print(type(chunked_documents[0]))

print("=" * 60)

print(chunked_documents[0].page_content)
print(chunked_documents[0].metadata)


print("=" * 60)


