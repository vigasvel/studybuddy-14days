from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.loaders import load_all

DEFAULT_PERSIST_DIR = "./chroma_db"
DEFAULT_COLLECTION = "studybuddy"


def split_docs(docs, chunk_size: int = 1000, chunk_overlap: int = 200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings(model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    return HuggingFaceEmbeddings(model_name=model_name)


def build_index(
    persist_dir: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
    folder: str = "data",
    chunk_size: int = 1000,
    chunk_overlap: int = 200,
) -> Chroma:
    store = Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=persist_dir,
    )
    if not store.get(limit=1).get("ids"):
        raw_docs = load_all(folder)
        non_empty_docs = [d for d in raw_docs if d.page_content and d.page_content.strip()]
        chunks = split_docs(non_empty_docs, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        if chunks:
            store.add_documents(chunks)
    return store


def get_retriever(
    k: int = 4,
    search_type: str = "similarity",
    persist_dir: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
    fetch_k: int = 12,
    lambda_mult: float = 0.5,
):
    store = Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=persist_dir,
    )
    if search_type == "mmr":
        return store.as_retriever(
            search_type="mmr",
            search_kwargs={"k": k, "fetch_k": fetch_k, "lambda_mult": lambda_mult},
        )
    return store.as_retriever(search_type="similarity", search_kwargs={"k": k})
