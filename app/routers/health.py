from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from ..database import get_db

router = APIRouter(tags=["health"])


@router.get("/health")
def health(db: Session = Depends(get_db)):
    # Проверка, что БД реально отвечает
    db.execute(text("SELECT 1"))
    return {"status": "ok", "service": "hybrid-backend"}