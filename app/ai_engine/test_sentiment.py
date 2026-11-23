from app.ai_engine.sentiment_analyzer import analyze_sentiment
from app.database.database import SessionLocal
from app.database.models import Article
db = db = SessionLocal()

try :
    article = db.query(Article).first()

    if article is None:
        print("no article found")

    else:
        print("Tittle",article.title)

        sentiment = analyze_sentiment(
            article.title,article.description or ""
        )

        print("\n AI Generated Sentiment")
        print(sentiment)

finally:
    db.close()