from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.common.response import APIResponse
from app.api.dto.users.schema import TokenData
from app.config.database import get_db
from app.enum.like import LIKE_TAG, LIKE_PREFIX
from app.security.auth.oauth2 import get_current_user
from app.service.like.like_service import LikeService

router = APIRouter(prefix=LIKE_PREFIX, tags=[LIKE_TAG])

DbSession = Annotated[AsyncSession, Depends(get_db)]
CurrentUser = Annotated[TokenData, Depends(get_current_user)]


@router.post("/toggle-like/{blog_id}", status_code=status.HTTP_201_CREATED)
async def toggle_like(
    blog_id: UUID,
    db: DbSession,
    current_user: CurrentUser,
):
    like_service = LikeService(db)
    return await like_service.toggle_like_service(blog_id, current_user)

