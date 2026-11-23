from app.ai_engine.summarizer import get_llm

SENTIMENTS = [
    "Positive",
    "Negative",
    "Neutral"
]

def analyze_sentiment(title,description):
    llm = get_llm()
    prompt = f"""
    You are a technology news sentiment analysis system.

    Analyze the overall tone of the following news article.

    Choose exactly ONE sentiment:
    {", ".join(SENTIMENTS)}

    Rules:
    1. Positive: Favorable or good developments.
    2. Negative: Unfavorable, harmful or bad developments.
    3. Neutral: Mainly factual or informational reporting.
    4. Judge the tone of the news, not your personal opinion.
    5. Return only one sentiment from the available list.
    6. Do not provide explanations.

    Article Title: {title}

    Article Description: {description}

    Sentiment:
    """
    response = llm.invoke(prompt)
    sentiment = response.content.strip()

    for validate_sentiment in SENTIMENTS:
        if validate_sentiment.lower() == sentiment.lower():
            return validate_sentiment

    return "Nuetral"




