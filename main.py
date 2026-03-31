from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from repository import Repository, get_db


app = FastAPI()


@app.get("/")
def home_page(database: Session=Depends(get_db)):
    Repository(database).save_user()
    return "maybe not failed"


