from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.like.like_model import LikeModel


async def get_like_by_user_and_blog(db: AsyncSession, user_id: UUID, blog_id: UUID):

    total_stmt = select(func.count(LikeModel.id))
    total_like = (await db.execute(total_stmt)).scalar_one()

    result = await db.execute(
        select(LikeModel).where(LikeModel.user_id == user_id, LikeModel.blog_id == blog_id)
    )
    return result.scalar_one_or_none(), total_like


async def add_like(db: AsyncSession, user_id: UUID, blog_id: UUID):
    new_like = LikeModel(user_id=user_id, blog_id=blog_id)
    db.add(new_like)
    await db.commit()
    await db.refresh(new_like)
    return new_like


async def remove_like(db: AsyncSession, like_obj: LikeModel):
    await db.delete(like_obj)
    await db.commit()
