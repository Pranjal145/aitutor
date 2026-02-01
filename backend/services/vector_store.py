from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "active_context"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Single persistent vector store
vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings,
)


def reset_vector_store():

    try:
        vector_store._collection.delete(where={})
    except Exception:
        pass


def add_text_to_vector_store(text: str, metadata: dict):
    reset_vector_store()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)
    metadatas = [metadata for _ in chunks]

    vector_store.add_texts(chunks, metadatas=metadatas)
    vector_store.persist()


def search_vector_store(query: str, k: int = 4):
    return vector_store.similarity_search(query, k=k)
