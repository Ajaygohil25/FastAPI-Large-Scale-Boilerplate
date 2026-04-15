from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.comment.schema import CommentResponseSchema
from app.api.dto.common.response import APIResponse
from app.dao.blog.blog_dao import get_blog_by_blog_id
from app.dao.comment.comment_dao import (
    add_comment,
    add_reply,
    delete_comment,
    get_comment_by_id,
    get_comments_by_blog_id,
    update_comment_repo,
)
from app.enum.comment import (
    COMMENT_POSTED_SUCCESSFULLY,
    COMMENTS_FETCHED_SUCCESSFULLY,
    COMMENT_UPDATED_SUCCESSFULLY,
    COMMENT_DELETED_SUCCESSFULLY,
    REPLY_POSTED_SUCCESSFULLY,
    COMMENT_NOT_FOUND,
    BLOG_NOT_FOUND,
    NOT_AUTHORIZED_TO_UPDATE_COMMENT,
    NOT_AUTHORIZED_TO_DELETE_COMMENT,
    COMMENT_ALREADY_HAS_REPLY
)


class CommentService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def post_comment_service(self, request_data, current_user):
        blog = await get_blog_by_blog_id(self.db, request_data.blog_id)

        if not blog:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BLOG_NOT_FOUND)

        comment = await add_comment(
            self.db,
            request_data.comment,
            current_user.user_id,
            request_data.blog_id,
        )

        return APIResponse.success_response(
            message=COMMENT_POSTED_SUCCESSFULLY,
            status_code=status.HTTP_201_CREATED,
            data=CommentResponseSchema.model_validate(comment, from_attributes=True),
        )

    async def get_comments_service(self, blog_id: UUID):
        comments = await get_comments_by_blog_id(self.db, blog_id)
        return APIResponse.success_response(
            message=COMMENTS_FETCHED_SUCCESSFULLY,
            status_code=status.HTTP_200_OK,
            data=[CommentResponseSchema.model_validate(c, from_attributes=True) for c in comments],
        )

    async def update_comment_service(self, comment_id: UUID, request_data, current_user):
        comment = await get_comment_by_id(self.db, comment_id)
        if not comment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=COMMENT_NOT_FOUND)

        if comment.user_id != current_user.user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=NOT_AUTHORIZED_TO_UPDATE_COMMENT,
            )

        updated_comment = await update_comment_repo(self.db, comment, request_data.comment)
        return APIResponse.success_response(
            message=COMMENT_UPDATED_SUCCESSFULLY,
            status_code=status.HTTP_200_OK,
            data=CommentResponseSchema.model_validate(updated_comment, from_attributes=True),
        )

    async def delete_comment_service(self, comment_id: UUID, current_user):
        comment = await get_comment_by_id(self.db, comment_id)
        if not comment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=COMMENT_NOT_FOUND)

        if comment.user_id != current_user.user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=NOT_AUTHORIZED_TO_DELETE_COMMENT,
            )

        await delete_comment(self.db, comment)
        return APIResponse.success_response(
            message=COMMENT_DELETED_SUCCESSFULLY,
            status_code=status.HTTP_200_OK,
            data=None,
        )

    async def reply_comment_service(self, comment_id: UUID, request_data, current_user):
        comment = await get_comment_by_id(self.db, comment_id)

        if not comment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=COMMENT_NOT_FOUND)

        if comment.reply:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=COMMENT_ALREADY_HAS_REPLY,
            )

        replied_comment = await add_reply(self.db, comment, request_data.reply, current_user.user_id)
        return APIResponse.success_response(
            message=REPLY_POSTED_SUCCESSFULLY,
            status_code=status.HTTP_201_CREATED,
            data=CommentResponseSchema.model_validate(replied_comment, from_attributes=True),
        )

