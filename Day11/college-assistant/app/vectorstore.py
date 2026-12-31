from langchain_chroma import Chroma

from app.embeddings import get_embedding_model


DB_DIRECTORY = "vectorstore"

COLLECTION_NAME = "college_knowledge"


def create_vectorstore(chunks, ids=None):

    embedding_model = get_embedding_model()

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=DB_DIRECTORY
    )

    if ids is None:

        vectorstore.add_documents(
            documents=chunks
        )

    else:

        vectorstore.add_documents(
            documents=chunks,
            ids=ids
        )

    return vectorstore


def load_vectorstore():

    embedding_model = get_embedding_model()

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=DB_DIRECTORY
    )