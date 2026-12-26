from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/memory", tags=["memory"])


@router.post("", response_model=schemas.MemoryOut, status_code=201)
def upsert_memory(payload: schemas.MemoryUpsert, db: Session = Depends(get_db)):
    """Создать или обновить запись долговременной памяти пользователя."""
    try:
        return crud.upsert_memory(db, payload)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Не удалось сохранить память: {e}")


@router.get("", response_model=list[schemas.MemoryOut])
def list_memory(
    user_id: str = Query(..., min_length=1, max_length=64),
    db: Session = Depends(get_db),
):
    return crud.get_memories(db, user_id=user_id)


@router.delete("/{key}", status_code=204)
def delete_memory(
    key: str,
    user_id: str = Query(..., min_length=1, max_length=64),
    db: Session = Depends(get_db),
):
    ok = crud.delete_memory(db, user_id=user_id, key=key)
    if not ok:
        raise HTTPException(status_code=404, detail="Запись памяти не найдена")
    return None