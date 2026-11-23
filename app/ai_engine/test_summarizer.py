from app.ai_engine.summarizer import summarize_news
from app.database.database import SessionLocal
from app.database.models import Article

db = SessionLocal()

try:
    article =db.query(Article).first()

    if article is None:
        print("No articles found in database")
    else:
        print("orginal tittle",article.title)

        summary = summarize_news(
            article.title,
            article.description or ""
        )

    print("\n AI generated Summary:")
    print(summary)

finally:
    db.close()



