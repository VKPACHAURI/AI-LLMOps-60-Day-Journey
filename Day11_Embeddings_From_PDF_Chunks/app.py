'''
from langchain_community.document_loader import PyPdfLoader



from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
'''
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


# create load pdf 

loader = PyPDFLoader("sample.pdf")

documents  = loader.load()
print("=" * 60)
print(type(documents))
print("=" * 60)
print(len(documents))

# chunk thw pdf 

text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 500,
        chunk_overlap =100
        )
chunked_documents = text_splitter.split_documents(documents)

print(len(chunked_documents))
print(type(chunked_documents))

# load embedding model

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# genat eembeddings

embeddings = embedding_model.embed_documents(
        [doc.page_content for doc in chunked_documents]
)

#inspects the vectors
print(type(embeddings))
print(type(embeddings[0]))
print(len(embeddings))
print(len(embeddings[0]))















