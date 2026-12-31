from app.vectorstore import load_vectorstore


def get_retriever(k=3, source=None):

    vectorstore = load_vectorstore()

    search_kwargs = {
        "k": k
    }

    if source:

        search_kwargs["filter"] = {
            "source": source
        }

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs=search_kwargs
    )

    return retriever