from app.ai_engine.summarizer import get_llm

CATEGORIES =[
    "Artificial Intelligence",
    "Machine Learning",
    "Cybersecurity",
    "Startups",
    "Software",
    "Hardware",
    "Science & Technology",
    "Other"
]

def categorize_news(title,description):
    llm = get_llm()
    prompt = f"""
    You are a technology news classification system.

    Classify the following news article into exactly ONE category.

    Available categories:
    {", ".join(CATEGORIES)}

    Rules:
    1. Return only one category from the available list.
    2. Do not explain your answer.
    3. Do not create a new category.
    4. If the topic does not fit any category, return Other.

    Article Title: {title}

    Article Description: {description}

    Category:
    """

    response = llm.invoke(prompt)
    category = response.content.strip()

    for valid_category in CATEGORIES:
        if category.lower() == valid_category.lower():
            return valid_category

    return "other"