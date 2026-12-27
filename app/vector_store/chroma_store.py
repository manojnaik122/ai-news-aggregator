
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from pathlib import Path
from langchain_core.documents import Document
from app.database.database import SessionLocal
from app.database.models import Article

BASE_DIR = Path(__file__).resolve().parents[2]

# Persistent ChromaDB storage
CHROMA_PATH = BASE_DIR / "data" / "chroma_db"


# NEW: Load embedding model only when required
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def create_vector_store():
    db = SessionLocal()

    try:
        articles = db.query(Article).all()

        docs = []
        ids = []

        for article in articles:
            content = f"""
        Title:{article.title},
        Description:{article.description or ""},
        Summary:{article.summary or ""}
"""

            doc = Document(
                page_content=content,
                metadata={
                    "title": article.title,
                    "source": article.source,
                    "category": article.category or "Other",
                    "sentiment": article.sentiment or "Neutral",
                    "url": article.url
                }
            )

            docs.append(doc)

            ids.append(str(article.id))

        vector_store = Chroma.from_documents(
            documents=docs,
            embedding=get_embeddings(),  # CHANGED
            ids=ids,
            collection_name="news_articles",
            persist_directory=str(CHROMA_PATH)
        )

        print("Articles stored in Chromadb:", len(docs))

        return vector_store

    finally:
        db.close()


def load_vector_store():
    vector_store = Chroma(
        collection_name="news_articles",
        embedding_function=get_embeddings(),  # CHANGED
        persist_directory=str(CHROMA_PATH)
    )

    return vector_store


def update_vector_store():
    db = SessionLocal()

    try:
        vector_store = load_vector_store()

        existing_ids = set(vector_store.get()["ids"])

        articles = db.query(Article).all()

        docs = []
        ids = []

        for article in articles:
            article_id = str(article.id)

            if article_id in existing_ids:
                continue

            content = f"""
            Title:{article.title},
            Description: {article.description or ""},
            Summary:{article.summary or ""}"""

            doc = Document(
                page_content=content,
                metadata={
                    "title": article.title,
                    "source": article.source,
                    "category": article.category or "Other",
                    "sentiment": article.sentiment or "Neutral",
                    "url": article.url
                }
            )

            docs.append(doc)
            ids.append(article_id)

        if docs:
            vector_store.add_documents(
                documents=docs,
                ids=ids
            )

        print("New articles added:", len(docs))
        print("Total vectors:", vector_store._collection.count())

        return vector_store

    finally:
        db.close()
