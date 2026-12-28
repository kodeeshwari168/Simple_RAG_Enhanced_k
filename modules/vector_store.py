from pathlib import Path
import uuid

from langchain_chroma import Chroma
from modules.embedding import get_embedding_model

BASE_DIR = Path(__file__).resolve().parents[1]
VECTOR_DB_DIR = BASE_DIR / "vectorstore"

COLLECTION_NAME = "rag_documents"


def get_vector_store():
    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=str(VECTOR_DB_DIR)
    )

    return vector_store


def add_documents(chunks, metadatas=None):
    if not chunks:
        raise ValueError("No text chunks provided")

    vector_store = get_vector_store()

    ids = [str(uuid.uuid4()) for _ in chunks]

    vector_store.add_texts(
        texts=chunks,
        metadatas=metadatas,
        ids=ids
    )

    return len(chunks)

