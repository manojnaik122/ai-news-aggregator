import feedparser
import requests
from datetime import datetime, timezone


# Our technology news sources
RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
}


def collect_from_feed(source_name, feed_url):

    articles = []

    try:
        # Step 1: Fetch the RSS feed
        response = requests.get(
            feed_url,
            headers={"User-Agent": "AINewsAggregator/1.0"},
            timeout=15
        )

        response.raise_for_status()

        # Step 2: Parse XML using feedparser
        feed = feedparser.parse(response.content)

        # Step 3: Extract individual articles
        for entry in feed.entries:

            published = entry.get("published", entry.get("updated", ""))

            published_parsed = entry.get(
                "published_parsed",
                entry.get("updated_parsed")
            )

            if published_parsed:
                published = datetime(
                    *published_parsed[:6],
                    tzinfo=timezone.utc
                ).isoformat()

            article = {
                "title": entry.get("title", ""),
                "description": entry.get("summary", ""),
                "url": entry.get("link", ""),
                "source": source_name,
                "published_at": published
            }

            # Ignore entries without a title or URL
            if article["title"] and article["url"]:
                articles.append(article)

        print(f"{source_name}: {len(articles)} articles collected")

    except requests.RequestException as error:
        print(f"{source_name}: Network error - {error}")

    except Exception as error:
        print(f"{source_name}: Unexpected error - {error}")

    return articles


def collect_all_news():

    all_articles = []

    for source_name, feed_url in RSS_FEEDS.items():

        articles = collect_from_feed(source_name, feed_url)

        all_articles.extend(articles)

    return all_articles


if __name__ =="__main__":
    news = collect_all_news()
    print(f"Total articles collected: {len(news)}")

    for article in news:
        print("\n*****************************")
        print(f"Title: {article['title']}")
        print(f"description: {article['description']}")
        print(f"URL: {article['url']}")
        print(f"source :{article["source"]}")
        print(f"published_at:{article["published_at"]}")

