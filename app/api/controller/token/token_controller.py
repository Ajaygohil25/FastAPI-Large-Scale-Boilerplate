from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.token.schema import TokenSchema
from app.config.database import get_db
from app.enum.token import TOKEN_TAG, TOKEN_PREFIX
from app.service.token.refresh_token_service import RefreshTokenService

router = APIRouter(tags=[TOKEN_TAG], prefix=TOKEN_PREFIX)

DbSession = Annotated[AsyncSession, Depends(get_db)]


@router.post("/verify-access-token")
async def verify_token(token_data: TokenSchema, db: DbSession):
    refresh_token_service = RefreshTokenService(db)
    return await refresh_token_service.verify_access_token_service(token_data)


@router.post("/generate-access-token")
async def create_token_on_refresh_token(
    refresh_token_data: TokenSchema,
    db: DbSession,
):
    refresh_token_service = RefreshTokenService(db)
    return await refresh_token_service.create_access_token_on_refresh_token_service(
        refresh_token_data
    )
