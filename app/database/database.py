import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

database_url = URL.create(
    drivername = "mysql+pymysql",
    username = os.getenv("DB_USER"),
    password = os.getenv("DB_PASSWORD"),
    host = os.getenv("DB_HOST"),
    port = int(os.getenv("DB_PORT","3306")),
    database = os.getenv("DB_NAME")
)

engine = create_engine(
    database_url,
    echo=False,
    connect_args={
        "ssl": {
            "ca": str(BASE_DIR / "isrgrootx1.pem"
            )
        }
    },
    pool_recycle=300
)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
class Base(DeclarativeBase):
    pass
