from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..config import DEFAULT_HISTORY_LIMIT, MAX_HISTORY_LIMIT
from ..database import get_db

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("", response_model=schemas.MessageOut, status_code=201)
def create_message(payload: schemas.MessageCreate, db: Session = Depends(get_db)):
    """Сохранить сообщение (от пользователя или от любого ядра ИИ)."""
    try:
        return crud.create_message(db, payload)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Не удалось сохранить сообщение: {e}")


@router.get("/history", response_model=schemas.HistoryResponse)
def get_history(
    user_id: str = Query(..., min_length=1, max_length=64),
    limit: int = Query(DEFAULT_HISTORY_LIMIT, ge=1, le=MAX_HISTORY_LIMIT),
    before_id: Optional[int] = Query(None, ge=1),
    db: Session = Depends(get_db),
):
    """История диалогов пользователя в хронологическом порядке."""
    msgs = crud.get_history(db, user_id=user_id, limit=limit, before_id=before_id)
    return schemas.HistoryResponse(user_id=user_id, count=len(msgs), messages=msgs)