from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.comment.comment_model import CommentModel


async def add_comment(db: AsyncSession, comment: str, user_id: UUID, blog_id: UUID):
    new_comment = CommentModel(comment=comment, user_id=user_id, blog_id=blog_id)
    db.add(new_comment)
    await db.commit()
    result = await db.execute(
        select(CommentModel)
        .options(selectinload(CommentModel.user))
        .where(CommentModel.id == new_comment.id)
    )
    return result.scalar_one()


async def get_comment_by_id(db: AsyncSession, comment_id: UUID):
    result = await db.execute(select(CommentModel).where(CommentModel.id == comment_id))
    return result.scalar_one_or_none()


async def get_comments_by_blog_id(db: AsyncSession, blog_id: UUID):
    result = await db.execute(select(CommentModel).where(CommentModel.blog_id == blog_id))
    return result.scalars().all()


async def update_comment_repo(db: AsyncSession, comment_obj: CommentModel, new_content: str):
    comment_obj.comment = new_content
    await db.commit()
    await db.refresh(comment_obj)
    return comment_obj


async def delete_comment(db: AsyncSession, comment_obj: CommentModel):
    await db.delete(comment_obj)
    await db.commit()


async def add_reply(db: AsyncSession, comment_obj: CommentModel, reply_content: str, reply_by: UUID):
    comment_obj.reply = reply_content
    comment_obj.reply_by = reply_by
    await db.commit()
    await db.refresh(comment_obj)
    return comment_obj
