from fastapi import HTTPException
from starlette import status

from app.api.dto.blog.schema import BlogResponseSchema, BlogList
from app.api.dto.common.response import APIResponse
from app.dao.blog.blog_dao import get_blog_by_blog_id, post_blog_repository, get_all_blogs
from app.enum.blog import (
    BLOG_POSTED_SUCCESSFULLY,
    BLOG_UPDATED_SUCCESSFULLY,
    BLOG_FETCHED_SUCCESSFULLY,
    BLOGS_FETCHED_SUCCESSFULLY,
    BLOG_NOT_FOUND,
    NOT_AUTHORIZED_TO_UPDATE_BLOG,
    NO_BLOGS_FOUND
)


class BlogService:
    def __init__(self, db):
        self.db = db

    async def post_blog_service(self, request_data, current_user):
        await post_blog_repository(self.db, request_data, current_user.user_id)
        return APIResponse.success_response(
            message=BLOG_POSTED_SUCCESSFULLY,
            status_code=status.HTTP_201_CREATED,
        )

    async def update_blog_service(self, request_data, current_user, blog_id):
        blog = await get_blog_by_blog_id(self.db, blog_id)

        if not blog:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BLOG_NOT_FOUND)

        if blog.uploaded_by != current_user.user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=NOT_AUTHORIZED_TO_UPDATE_BLOG,
            )

        if request_data.title:
            blog.title = request_data.title

        if request_data.content:
            blog.content = request_data.content

        await self.db.commit()
        await self.db.refresh(blog)

        return APIResponse.success_response(
            message = BLOG_UPDATED_SUCCESSFULLY,
            status_code=status.HTTP_200_OK,
        )

    async def get_blog_by_id_service(self, blog_id):
        blog = await get_blog_by_blog_id(self.db, blog_id)

        if not blog:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BLOG_NOT_FOUND)

        return APIResponse.success_response(
            message = BLOG_FETCHED_SUCCESSFULLY,
            status_code = status.HTTP_200_OK,
            data = BlogResponseSchema.model_validate(blog, from_attributes=True),
        )

    async def get_all_blogs_service(self, current_user, page=1, page_size=10):
        limit = page_size
        offset = (page - 1) * page_size
        blogs, total = await get_all_blogs(self.db, current_user.user_id, limit, offset)

        if not blogs:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_BLOGS_FOUND)

        blogs_data = []

        for blog in blogs:
            blogs_data.append(BlogResponseSchema.model_validate(blog, from_attributes=True))


        return APIResponse.success_response(
            message = BLOGS_FETCHED_SUCCESSFULLY,
            status_code = status.HTTP_200_OK,
            data = BlogList(items=blogs_data, total = total, page = page, pages = (total + page_size - 1) // page_size),
        )




