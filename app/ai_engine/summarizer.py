from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq
load_dotenv()


def get_llm():
    return ChatGroq(model="openai/gpt-oss-120b",temperature=0)

def summarize_news(title,description):
    llm = get_llm()

    prompt =f"""You are a technology news summarizer.

    Summarize the following news in 2-3 sentences.
    Only use the information provided. Do not invent facts.

    Title: {title}

    Description: {description}
    """

    response = llm.invoke(prompt)

    return response.content

