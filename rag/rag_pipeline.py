from rag.retriever import get_retriever


def retrieve_context(question):

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = ""

    for doc in docs:

        context += doc.page_content + "\n"

    return context