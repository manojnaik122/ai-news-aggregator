from app.ingestion.rss_collector import collect_all_news
from app.preprocessing.cleaner import preprocess_articles

articles = collect_all_news()

cleaned_articles = preprocess_articles(articles)

for article in cleaned_articles[:5]:

    print("\n-----------------------------")
    print("Title:", article["title"])
    print("Description:", article["description"])
    print("Source:", article["source"])
    print("URL:", article["url"])