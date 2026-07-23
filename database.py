from wsgiref.handlers import BaseCGIHandler

from sqlalchemy.orm import sessionmaker , session , DeclarativeBase
import sqlalchemy
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:arsalan%40512@localhost:5432/blog"
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
        
class base(DeclarativeBase):
    pass