from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import logging

from database import get_db
from models import User
from schemas import UserCreate
from pydantic import ValidationError

logger = logging.getLogger(__name__)

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@router.post("/submit")
def submit_form(
    first_name: str = Form(...),
    last_name: str = Form(...),
    db: Session = Depends(get_db)
):
    try:
        user_data = UserCreate(first_name=first_name, last_name=last_name)
    except ValidationError as e:
        return JSONResponse(status_code=422, content={"detail": e.errors()})

    try:
        new_user = User(first_name=user_data.first_name, last_name=user_data.last_name)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        logger.info(f"FastAPI: Zapisano użytkownika {new_user.first_name} {new_user.last_name}")
        
        return {
            "status": "success",
            "data": {
                "first_name": new_user.first_name,
                "last_name": new_user.last_name
            }
        }
    except Exception as e:
        db.rollback()
        logger.error(f"FastAPI Błąd Bazy Danych: {e}")
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})