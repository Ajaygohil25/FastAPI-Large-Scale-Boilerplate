from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.common.response import APIResponse
from app.api.dto.like.schema import LikeResponseSchema
from app.dao.blog.blog_dao import get_blog_by_blog_id
from app.dao.like.like_dao import add_like, get_like_by_user_and_blog, remove_like
from app.enum.like import LIKE_STATUS_UPDATED, BLOG_NOT_FOUND


class LikeService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def toggle_like_service(self, blog_id: UUID, current_user):
        """
        Toggles the like status for a specific blog post. If the current user has
        already liked the blog, the like will be removed. If the user has not liked
        the blog yet, a new like will be added. The updated like status and other
        details are returned upon completion.
        """
        blog = await get_blog_by_blog_id(self.db, blog_id)

        if not blog:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BLOG_NOT_FOUND)

        existing_like, total_like = await get_like_by_user_and_blog(self.db, current_user.user_id, blog_id)

        if existing_like:
            await remove_like(self.db, existing_like)
            is_liked = False
            total_like -= 1
        else:
            await add_like(self.db, current_user.user_id, blog_id)
            is_liked = True
            total_like += 1

        return APIResponse.success_response(
            message=LIKE_STATUS_UPDATED,
            status_code=status.HTTP_201_CREATED,
            data=LikeResponseSchema(is_liked=is_liked, like_count=total_like),
        )


