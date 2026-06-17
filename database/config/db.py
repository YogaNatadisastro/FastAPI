from sqlmodel import create_engine, Session
from typing import Generator
from database.config.config import settings

engine = create_engine(
    settings.database_url,
    echo=True
)

def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session