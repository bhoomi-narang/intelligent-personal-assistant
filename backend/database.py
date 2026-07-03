#  SQLAlcehmy imports
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# importing Database url from congif
from config import settings

#  creating engine, session and base
engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine,
)

Base = declarative_base()
