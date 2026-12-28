from modules.vector_store import get_vector_store


def retrieve_documents(query, k=3):
    """
    Retrieve the most relevant document chunks
    from Chroma Vector Database.
    """

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query cannot be empty")

    if k <= 0:
        raise ValueError("k must be greater than zero")

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results


def retrieve_context(query, k=3):
    """
    Convert retrieved document chunks into context text.
    """

    documents = retrieve_documents(query, k)

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    return context