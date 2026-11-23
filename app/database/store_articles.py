
from app.ingestion.rss_collector import collect_all_news
from app.preprocessing.cleaner import preprocess_articles
from app.database.database import SessionLocal
from app.database.models import Article
from app.ai_engine.summarizer import summarize_news
from app.ai_engine.categorizer import categorize_news
from app.ai_engine.sentiment_analyzer import analyze_sentiment


def save_articles():
    articles = collect_all_news()
    cleaned_articles = preprocess_articles(articles)
    db = SessionLocal()

    try:
        existing_urls = {
            url[0] for url in db.query(Article.url).all()
        }

        saved_count = 0
        skipped_count = 0
        summarized_count = 0
        categorized_count = 0
        sentiment_count = 0

        # NEW: Keep track of only newly inserted articles
        new_articles = []

        for article in cleaned_articles:
            if article["url"] in existing_urls:
                skipped_count += 1
                continue

            new_article = Article(
                title=article['title'],
                description=article["description"],
                url=article["url"],
                source=article["source"],
                published_at=article["published_at"]
            )

            db.add(new_article)
            existing_urls.add(article["url"])

            # NEW: Add newly inserted article to this list
            new_articles.append(new_article)

            saved_count += 1

        db.flush()

        # CHANGED: Process only newly inserted articles
        articles_to_process = new_articles

        # Summarization loop
        for article in articles_to_process:
            try:
                summary = summarize_news(
                    article.title,
                    article.description or ""
                )

                article.summary = summary
                summarized_count += 1

                print("Summarized:", article.title)

            except Exception as error:
                print("Summary failed:", article.title, error)

        # Categorization loop
        for article in articles_to_process:
            try:
                category = categorize_news(
                    article.title,
                    article.description or ""
                )

                article.category = category
                categorized_count += 1

                print("Categorized:", article.title, "->", category)

            except Exception as error:
                print("Categorization failed:", article.title, error)

        # Sentiment analysis loop
        for article in articles_to_process:
            try:
                sentiment = analyze_sentiment(
                    article.title,
                    article.description or ""
                )

                article.sentiment = sentiment
                sentiment_count += 1

                print("Sentiment:", article.title, "->", sentiment)

            except Exception as error:
                print("Sentiment analysis failed:", article.title, error)

        db.commit()

        return {
    "new_articles": saved_count,
    "existing_articles_skipped": skipped_count,
    "summarized": summarized_count,
    "categorized": categorized_count,
    "sentiment_analyzed": sentiment_count
}

    except Exception as error:
        db.rollback()
        print("Error while saving articles:", error)
        raise
    finally:
        db.close()


if __name__ == "__main__":
    save_articles()
