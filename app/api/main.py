from fastapi import FastAPI
from pydantic import BaseModel
from app.ai_engine.rag_pipeline import ask_news_question
from sqlalchemy.orm import Session 
from app.database.database import SessionLocal
from app.database.models import Article
from sqlalchemy import or_
from app.ai_engine.retriever import get_retriever
from app.database.store_articles import save_articles
from app.vector_store.chroma_store import update_vector_store
app = FastAPI(
    title="AI News Aggregator API",
    description="API for AI-powered technology news",
    version="1.0.0"
)

class QuestionRequest(BaseModel):
    question : str


@app.get("/")
def home():
    return {
        "message":"AI News Aggregator API is running!"
    }

@app.post("/ask")
def ask_question(request : QuestionRequest):
    result = ask_news_question(request.question)

    return result
@app.get("/articles")

def get_articles(
    limit: int = 20,
    category: str = None,
    search: str = None,
    skip: int =0
):
    db = SessionLocal()

    try :
        query = db.query(Article)

        if category:
            query = query.filter(Article.category == category)

        if search:
            search_term = f"%{search}%"

            query = query.filter(
                or_(
                Article.title.ilike(search_term),
            Article.description.ilike(search_term),
            Article.summary.ilike(search_term)
                )
            )
        articles = query.order_by(
            Article.published_at.desc()
        ).offset(skip).limit(limit).all()
        
        return[{
             "id": article.id,
                "title": article.title,
                "description": article.description,
                "summary": article.summary,
                "category": article.category,
                "sentiment": article.sentiment,
                "source": article.source,
                "url": article.url,
                "published_at": article.published_at
        }
        for article in articles]


    finally:
        db.close()

@app.get("/articles/count")
def get_articles_count(category : str = None,search : str =None):
    db = SessionLocal()

    try :
        query = db.query(Article)
        if category:
            query = query.filter(Article.category == category)
        if search:
            search_term = f"%{search}%"

            query = query.filter(
                or_(Article.title.ilike(search_term),
                    Article.description.ilike(search_term),
                    Article.summary.ilike(search_term) )
            )

        return {"total" :query.count()}

    finally:
        db.close()
        
@app.get("/semantic-search")
def semantic_search(query :str,limit :int =5):

    retriever = get_retriever()

    # Retrieve semantically relevant articles
    results = retriever.invoke(query)

    # Return article details
    return [
        {
            "title": doc.metadata["title"],
            "category": doc.metadata["category"],
            "source": doc.metadata["source"],
            "url": doc.metadata["url"],
            "content": doc.page_content
        }
        for doc in results[:limit]
    ]

@app.post("/refresh")
def refresh_news():

    # Step 1: Collect and save new articles
    stats = save_articles()

    # Step 2: Synchronize ChromaDB
    vector_store = update_vector_store()

    return {
        "message": "News refresh completed successfully!",
        "database": stats,
        "total_vectors": vector_store._collection.count()
    }

