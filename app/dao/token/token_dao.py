import hmac
from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.token.blacklist_token_model import BlackListToken
from app.models.token.password_reset_token_model import PasswordResetTokenModel
from app.utils.util_functions import hash_token


async def blacklist_token(token, db):
    try:
        access_token = BlackListToken(token=token)
        db.add(access_token)
        await db.commit()
        await db.refresh(access_token)
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


async def check_if_token_blacklisted(token, db):
    try:
        result = await db.execute(select(BlackListToken).where(BlackListToken.token == token))
        return result.scalar_one_or_none()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def add_reset_password_token(reset_password_token, user_id, token_expire_time, db):
    try:
        reset_password_token = PasswordResetTokenModel(
            user_id=user_id,
            token_hash=reset_password_token,
            expires_at=token_expire_time,
        )
        db.add(reset_password_token)
        await db.commit()
        await db.refresh(reset_password_token)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def verify_and_use_token(db: AsyncSession, token: str) -> bool:
    stmt = (
        select(PasswordResetTokenModel)
        .where(
            PasswordResetTokenModel.used == False,
            PasswordResetTokenModel.expires_at > datetime.now(timezone.utc),
        )
        .order_by(PasswordResetTokenModel.created_at.desc())
    )

    result = await db.execute(stmt)
    tokens = result.scalars().all()

    if not tokens:
        return False

    incoming_hash = hash_token(token)

    for row in tokens:
        if hmac.compare_digest(row.token_hash, incoming_hash):
            row.used = True
            await db.commit()
            return row.user_id

    return False
