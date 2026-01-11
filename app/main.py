from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.db.database import get_db

app = FastAPI()

templates = Jinja2Templates(directory="app/templates")


@app.get("/health")
def health_check(db: Session = Depends(get_db)) -> dict:
    _ = db
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
