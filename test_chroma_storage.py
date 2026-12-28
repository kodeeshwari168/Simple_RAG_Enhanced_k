import traceback
import uuid

print("STEP 1: Test started", flush=True)

try:
    from modules.embedding import get_embedding_model
    from modules.vector_store import get_vector_store

    print("STEP 2: Modules imported", flush=True)

    text = "RAG combines document retrieval with Large Language Models."

    embedding_model = get_embedding_model()
    embeddings = embedding_model.embed_documents([text])

    print("STEP 3: Embedding generated", flush=True)

    db = get_vector_store()

    print("STEP 4: Database connected", flush=True)

    db._collection.add(
        ids=[str(uuid.uuid4())],
        documents=[text],
        embeddings=embeddings
    )

    print("STEP 5: STORAGE SUCCESS", flush=True)

except Exception:
    print("ERROR FOUND:", flush=True)
    traceback.print_exc()