from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Sesuaikan user, password, dan port PostgreSQL lokal Anda
DATABASE_URL = "postgresql+psycopg2://postgres:admin@localhost:5432/db_heart_prediction"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()