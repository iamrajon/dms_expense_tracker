from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker 
from dotenv import load_dotenv
import os 

load_dotenv()

# load database configuration
# DB_NAME = os.getenv("POSTGRES_DB", "expense_db")
# DB_USER = os.getenv("POSTGRES_USER", "postgres")
# DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
# # DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
# DB_HOST = os.getenv("POSTGRES_HOST", "db")  # from docker-compose
# DB_PORT = os.getenv("POSTGRES_PORT", "5431")

# # url for postgres database connection
# DATABASE_URL = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()