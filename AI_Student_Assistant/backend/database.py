from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#students.db create
DATABASE_URL = "sqlite:///./students.db"


#engine means database connection
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()