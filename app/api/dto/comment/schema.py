from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class CommentInputSchema(BaseModel):
    comment: str
    blog_id: UUID


class CommentUpdateSchema(BaseModel):
    comment: str


class ReplyInputSchema(BaseModel):
    reply: str


class CommentResponseSchema(BaseModel):
    id: UUID
    comment: str
    user_id: UUID
    blog_id: UUID
    reply: Optional[str] = None
    reply_by: Optional[UUID] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

