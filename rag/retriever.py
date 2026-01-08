def retrieve_docs(vector_store, query, k=3):
    """
    Retrieve top-k relevant document chunks from vector store
    """
    return vector_store.similarity_search(query, k=k)
