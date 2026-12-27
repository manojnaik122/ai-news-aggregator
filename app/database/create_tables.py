from app.database.database import engine, Base
from app.database.models import Article

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")