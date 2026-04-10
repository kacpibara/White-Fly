import logging
from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from database import get_db
from models import User
from schemas import UserCreate
from pydantic import ValidationError

logger = logging.getLogger(__name__)

router = APIRouter()
templates = Jinja2Templates(directory="templates")

limiter = Limiter(key_func=get_remote_address)

fingerprint_cache = {}

def check_fingerprint_rate_limit(vid: str) -> bool:
    now = datetime.now()
    if vid not in fingerprint_cache:
        fingerprint_cache[vid] = []
    
    fingerprint_cache[vid] = [t for t in fingerprint_cache[vid] if now - t < timedelta(minutes=1)]
    
    if len(fingerprint_cache[vid]) >= 3:
        return False
    
    fingerprint_cache[vid].append(now)
    return True

@router.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@router.post("/submit")
def submit_form(
    request: Request,
    first_name: str = Form(...),
    last_name: str = Form(...),
    website: str = Form(None),
    visitor_id: str = Form(None),
    db: Session = Depends(get_db)
):
    
    if website:
        logger.warning(f"Zablokowano bota (Honeypot)! IP: {request.client.host}")
        return JSONResponse(status_code=403, content={"status": "error", "message": "Bot detected."})
    
    if visitor_id:
        if not check_fingerprint_rate_limit(visitor_id):
            logger.warning(f"Zablokowano bota (Fingerprint Limit)! ID: {visitor_id}")
            return JSONResponse(status_code=429, content={"status": "error", "message": "Zbyt wiele zapytań z tego urządzenia. Zwolnij!"})
    else:
        logger.warning(f"Brak Fingerprinta! IP: {request.client.host}")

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