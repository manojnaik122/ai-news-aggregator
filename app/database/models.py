from sqlalchemy import Column,Integer,String,Text
from app.database.database import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer,primary_key = True,index = True)

    title = Column(String(500),nullable = False)
    description =Column(Text,nullable = True)

    url = Column(String(500),unique =True,nullable =False)

    source = Column(String(100),nullable = False)
    published_at = Column(String(100), nullable=True)
    summary = Column(Text, nullable=True)
    category = Column(String(100), nullable=True)
    sentiment = Column(String(20), nullable=True)


