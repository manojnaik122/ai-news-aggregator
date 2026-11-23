from app.ai_engine.categorizer import categorize_news
from app.database.database import SessionLocal
from app.database.models import Article

db = SessionLocal()

try :
    article = db.query(Article).first()

    if article is None:
        print("NO article is found")

    else:
        print("Title:", article.title)

        category = categorize_news(
            article.title,
            article.description or ""
        )

        print("\n AI Generated Category")
        print(category)


finally:
    db.close()
    