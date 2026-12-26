from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator
from .config import MAX_MESSAGE_LENGTH


Role = Literal["user", "assistant", "system"]


class MessageCreate(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=64)
    role: Role
    content: str = Field(..., min_length=1, max_length=MAX_MESSAGE_LENGTH)
    source: Optional[str] = Field(default=None, max_length=32)

    @field_validator("content")
    @classmethod
    def strip_content(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("content не может быть пустым")
        return v


class MessageOut(BaseModel):
    id: int
    user_id: str
    role: Role
    content: str
    source: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class MemoryUpsert(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=64)
    key: str = Field(..., min_length=1, max_length=128)
    value: str = Field(..., min_length=1, max_length=MAX_MESSAGE_LENGTH)
    importance: int = Field(default=5, ge=1, le=10)


class MemoryOut(BaseModel):
    id: int
    user_id: str
    key: str
    value: str
    importance: int
    updated_at: datetime

    class Config:
        from_attributes = True


class HistoryResponse(BaseModel):
    user_id: str
    count: int
    messages: list[MessageOut]