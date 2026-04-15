

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.dto.blog.schema import BlogInputSchema
from app.models.blog.blog_model import BlogModel


async def post_blog_repository(db: AsyncSession, request_data: BlogInputSchema, user_id: str):
    blog_data = BlogModel(
        title=request_data.title,
        content=request_data.content,
        uploaded_by=user_id,
    )
    db.add(blog_data)
    await db.commit()
    await db.refresh(blog_data)


async def get_blog_by_blog_id(db: AsyncSession, blog_id):
    blog = await db.execute(
        select(BlogModel).where(BlogModel.id == blog_id)
        .options(selectinload(BlogModel.user))
    )
    return blog.scalar_one_or_none()

async def get_all_blogs(db: AsyncSession, user_id, limit, offset):

    total_stmt = select(func.count(BlogModel.id)).where(BlogModel.uploaded_by == user_id)
    total = (await db.execute(total_stmt)).scalar_one()

    blogs = await db.execute(
        select(BlogModel)
        .where(BlogModel.uploaded_by == user_id)
        .options(selectinload(BlogModel.user))
        .offset(offset).limit(limit)
    )
    return blogs.scalars().all(), total
