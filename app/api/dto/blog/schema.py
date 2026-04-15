import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from app.api.dto.users.schema import UserResponse


class BlogInputSchema(BaseModel):
    title: str
    content: str


class BlogUpdateSchema(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class BlogResponseSchema(BaseModel):
    id: UUID
    title: str
    content: str
    created_at: datetime.datetime
    user: UserResponse

    class Config:
        from_attributes = True


class BlogList(BaseModel):
    items: list[BlogResponseSchema]
    total: int
    page: int
    pages: int
