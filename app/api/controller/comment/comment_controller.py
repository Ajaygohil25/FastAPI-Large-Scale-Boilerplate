from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.comment.schema import CommentInputSchema, CommentUpdateSchema, ReplyInputSchema
from app.api.dto.users.schema import TokenData
from app.config.database import get_db
from app.enum.comment import COMMENT_TAG, COMMENT_PREFIX
from app.security.auth.oauth2 import get_current_user
from app.service.comment.comment_service import CommentService

router = APIRouter(prefix=COMMENT_PREFIX, tags=[COMMENT_TAG])

DbSession = Annotated[AsyncSession, Depends(get_db)]
CurrentUser = Annotated[TokenData, Depends(get_current_user)]


@router.post("/post-comment", status_code=status.HTTP_201_CREATED)
async def post_comment(
    request_data: CommentInputSchema,
    db: DbSession,
    current_user: CurrentUser,
):
    comment_service = CommentService(db)
    return await comment_service.post_comment_service(request_data, current_user)


@router.get("/get-comments/{blog_id}", status_code=status.HTTP_200_OK)
async def get_comments(blog_id: UUID, db: DbSession):
    comment_service = CommentService(db)
    return await comment_service.get_comments_service(blog_id)


@router.patch("/update-comment/{comment_id}", status_code=status.HTTP_200_OK)
async def update_comment(
    comment_id: UUID,
    request_data: CommentUpdateSchema,
    db: DbSession,
    current_user: CurrentUser,
):
    comment_service = CommentService(db)
    return await comment_service.update_comment_service(comment_id, request_data, current_user)


@router.delete("/delete-comment/{comment_id}", status_code=status.HTTP_200_OK)
async def delete_comment(
    comment_id: UUID,
    db: DbSession,
    current_user: CurrentUser,
):
    comment_service = CommentService(db)
    return await comment_service.delete_comment_service(comment_id, current_user)


@router.post("/reply-comment/{comment_id}", status_code=status.HTTP_201_CREATED)
async def reply_comment(
    comment_id: UUID,
    request_data: ReplyInputSchema,
    db: DbSession,
    current_user: CurrentUser,
):
    comment_service = CommentService(db)
    return await comment_service.reply_comment_service(comment_id, request_data, current_user)
