from app.ai_engine.retriever import get_retriever
from app.ai_engine.summarizer import get_llm

def ask_news_question(question):
    retriever = get_retriever()

    documents = retriever.invoke(question)

    context ="\n\n".join(
        doc.page_content for doc in documents
    )

    llm = get_llm()

    prompt = f"""
    You are an AI technology news assistant.

    Answer the user's question using ONLY the
    following retrieved news articles.

    If the answer is not available in the articles,
    clearly say that the available news does not
    contain enough information.

    Retrieved News:
    {context}

    User Question:
    {question}

    Answer:
    """
    response = llm.invoke(prompt)

    sources =[]
    for doc in documents:
        source ={
            "title": doc.metadata["title"],
            "url":doc.metadata["url"]
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer":response.content,
        "sources":sources
    }


