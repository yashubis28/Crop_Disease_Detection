"""Database configuration and session dependency for the API."""

import os

from sqlalchemy.engine import URL
from sqlmodel import SQLModel, Session, create_engine
from dotenv import load_dotenv


load_dotenv()

DATABASE_URL = URL.create(
    "mysql+pymysql",
    username=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    host=os.getenv("MYSQL_HOST", "localhost"),
    port=int(os.getenv("MYSQL_PORT", "3306")),
    database=os.getenv("MYSQL_DATABASE", "plant_disease"),
)

# Keep SQL logging disabled during normal operation; enable echo temporarily while debugging.
engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True)

def create_tables() -> None:
    """Create any missing database tables declared by SQLModel models."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Yield a database session for a request and close it when the request ends."""
    with Session(engine) as session:
        yield session