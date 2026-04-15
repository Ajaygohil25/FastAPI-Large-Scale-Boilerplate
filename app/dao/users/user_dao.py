from fastapi import HTTPException
from sqlalchemy import select

from app.models.users.user_model import User
from app.security.password.hashing import Hash


async def get_user_by_mail_id(email_id, db):
    try:
        result = await db.execute(select(User).where(User.email == email_id))
        return result.scalar_one_or_none()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def get_user_by_user_id(user_id, db):
    try:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def register_user(user_data, db):
    try:
        user = User(**user_data.model_dump())
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


async def update_user_password(user_data, new_password, db):
    try:
        user_data.password = Hash.encrypt(new_password)
        await db.commit()
        await db.refresh(user_data)
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
