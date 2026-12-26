from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from . import models, schemas


def get_or_create_user(db: Session, user_id: str) -> models.User:
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    if user:
        return user
    user = models.User(user_id=user_id)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        user = db.query(models.User).filter(models.User.user_id == user_id).first()
    else:
        db.refresh(user)
    return user


def create_message(db: Session, payload: schemas.MessageCreate) -> models.Message:
    get_or_create_user(db, payload.user_id)
    msg = models.Message(
        user_id=payload.user_id,
        role=payload.role,
        content=payload.content,
        source=payload.source,
        created_at=datetime.utcnow(),
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_history(
    db: Session,
    user_id: str,
    limit: int = 50,
    before_id: Optional[int] = None,
) -> list[models.Message]:
    q = db.query(models.Message).filter(models.Message.user_id == user_id)
    if before_id is not None:
        q = q.filter(models.Message.id < before_id)
    # Берём последние N, затем разворачиваем в хронологический порядок
    rows = q.order_by(models.Message.id.desc()).limit(limit).all()
    rows.reverse()
    return rows


def upsert_memory(db: Session, payload: schemas.MemoryUpsert) -> models.Memory:
    get_or_create_user(db, payload.user_id)
    mem = (
        db.query(models.Memory)
        .filter(models.Memory.user_id == payload.user_id, models.Memory.key == payload.key)
        .first()
    )
    if mem is None:
        mem = models.Memory(
            user_id=payload.user_id,
            key=payload.key,
            value=payload.value,
            importance=payload.importance,
        )
        db.add(mem)
    else:
        mem.value = payload.value
        mem.importance = payload.importance
        mem.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(mem)
    return mem


def get_memories(db: Session, user_id: str) -> list[models.Memory]:
    return (
        db.query(models.Memory)
        .filter(models.Memory.user_id == user_id)
        .order_by(models.Memory.importance.desc(), models.Memory.updated_at.desc())
        .all()
    )


def delete_memory(db: Session, user_id: str, key: str) -> bool:
    mem = (
        db.query(models.Memory)
        .filter(models.Memory.user_id == user_id, models.Memory.key == key)
        .first()
    )
    if mem is None:
        return False
    db.delete(mem)
    db.commit()
    return True