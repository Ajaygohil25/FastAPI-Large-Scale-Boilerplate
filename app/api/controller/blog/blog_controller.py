from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.blog.schema import BlogInputSchema, BlogUpdateSchema
from app.api.dto.users.schema import TokenData
from app.config.database import get_db
from app.enum.blog import BLOG_TAG, BLOG_PREFIX
from app.security.auth.oauth2 import get_current_user
from app.service.blog.blog_service import BlogService

router = APIRouter(tags=[BLOG_TAG], prefix=BLOG_PREFIX)

DbSession = Annotated[AsyncSession, Depends(get_db)]
CurrentUser = Annotated[TokenData, Depends(get_current_user)]


@router.post("/post-blog")
async def post_blog(
    request_data: BlogInputSchema,
    current_user: CurrentUser,
    db: DbSession,
):
    blog_obj = BlogService(db)
    return await blog_obj.post_blog_service(request_data, current_user)


@router.patch("/update-blog/{blog_id}")
async def update_blog(
    blog_id,
    request_data: BlogUpdateSchema,
    current_user: CurrentUser,
    db: DbSession,
):
    blog_obj = BlogService(db)
    return await blog_obj.update_blog_service(request_data, current_user, blog_id)


@router.get("/get-blog/{blog_id}")
async def get_blog(
    blog_id,
    current_user: CurrentUser,
    db: DbSession,
):
    blog_obj = BlogService(db)
    return await blog_obj.get_blog_by_id_service(blog_id)

@router.get("/get-all-blogs")
async def get_all_blogs(
    current_user: CurrentUser,
    db: DbSession,
):
    blog_obj = BlogService(db)
    return await blog_obj.get_all_blogs_service(current_user)