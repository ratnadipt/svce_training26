from app.retriever import get_retriever
from app.llm import get_llm
from app.prompts import college_prompt
from langchain_core.output_parsers import StrOutputParser


def format_documents(documents):
    formatted_context = []

    for doc in documents:
        source = doc.metadata.get("source", "Unknown source")

        formatted_context.append(
            f"Source: {source}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(formatted_context)


def build_rag_chain():
    llm = get_llm()

    rag_chain = college_prompt | llm | StrOutputParser()

    return rag_chain


def ask_college(question):
    retriever = get_retriever(k=3)

    documents = retriever.invoke(question)

    context = format_documents(documents)

    rag_chain = build_rag_chain()

    answer = rag_chain.invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": answer,
        "sources": documents
    }