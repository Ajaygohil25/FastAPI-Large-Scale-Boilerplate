from fastapi import HTTPException
from starlette import status

from app.api.dto.common.response import APIResponse
from app.api.dto.token.schema import NewToken
from app.enum.token import (
    INVALID_ACCESS_TOKEN,
    REFRESH_TOKEN_INVALID,
    TOKEN_SUB,
    TOKEN_USER_ID,
    TOKENS_CREATED_SUCCESSFULLY,
    VALID_ACCESS_TOKEN,
)
from app.enum.token import BEARER
from app.security.auth.token_management import create_access_token, verify_access_token


class RefreshTokenService:
    def __init__(self, db):
        self.db = db

    async def verify_access_token_service(self, token_data):
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=INVALID_ACCESS_TOKEN,
            headers={"WWW-Authenticate": BEARER},
        )
        if await verify_access_token(self.db, token_data.token, credentials_exception):
            return APIResponse.success_response(message=VALID_ACCESS_TOKEN)
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=INVALID_ACCESS_TOKEN)

    async def create_access_token_on_refresh_token_service(self, refresh_token_data):
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=REFRESH_TOKEN_INVALID,
        )

        token_data = await verify_access_token(
            self.db,
            refresh_token_data.token,
            credentials_exception,
            check_refresh=True,
        )

        if token_data:
            data = {
                TOKEN_SUB: token_data.email,
                TOKEN_USER_ID: str(token_data.user_id),
            }
            new_access_token = create_access_token(data)
            return APIResponse.success_response(
                message=TOKENS_CREATED_SUCCESSFULLY,
                data=NewToken(
                    access_token=new_access_token,
                    refresh_token=refresh_token_data.token,
                    token_type=BEARER,
                ),
            )

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=REFRESH_TOKEN_INVALID)

