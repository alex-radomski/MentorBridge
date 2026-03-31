import os
from typing import Iterator
from uuid import uuid4

from dotenv import load_dotenv
from sqlalchemy import create_engine, delete, select, update
from sqlalchemy.orm import Session, sessionmaker

from models import UserDB

load_dotenv()
engine = create_engine(os.getenv("DB_URL"), echo=False)  # type: ignore
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Database Dependency
def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Repository:
    # Accepts a database session on creation so all methods can use the same connection.
    def __init__(self, session: Session):
        self.session = session

    def save_user(self):
        user = UserDB(id = uuid4(), first_name = "jafoswidjfowmefgowiegasd")
        self.session.add(user)
        self.session.commit()
        return user