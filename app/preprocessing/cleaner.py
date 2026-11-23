import re
import html
from urllib.parse import urlsplit,urlunsplit

def clean_text(text):
    """Remove HTML tags and clean unnecessary whitespace."""

    if not text:
        return ""

    text = html.unescape(text)
    text =re.sub(r"<[^>]+>", " ", text)

    text= re.sub(r"\s+"," ",text)

    return text.strip()

def normalize_url(url):
    """Normalise URLS to help identity duplicate articles"""

    parts = urlsplit( url.strip())

    normalized = urlunsplit((
        parts.scheme.lower(),
        parts.netloc.lower(),
        parts.path.rstrip("/"),
        parts.query,
        ""
    ))
    return normalized

def preprocess_articles(articles):
    cleaned_articles =[]
    seen_urls = set()

    for article in articles:
        title = clean_text(article.get("title",""))
        description = clean_text(article.get("description",""))
        url= article.get("url","").strip()

        if not title or not url:
            continue

        normalized_url = normalize_url(url)

        if normalized_url in seen_urls:
            continue
        seen_urls.add(normalized_url)

        clean_article={
            "title":title,
            "description":description,
            "url":url,
            "source":article.get("source",""),
            "published_at":article.get("published_at","")
        }

        cleaned_articles.append(clean_article)

    print("Original articles:", len(articles))
    print("Cleaned articles:", len(cleaned_articles))
    print("Duplicates removed:", len(articles) - len(cleaned_articles))

    return cleaned_articles
