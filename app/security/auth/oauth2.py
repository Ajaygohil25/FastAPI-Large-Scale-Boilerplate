from typing import Annotated

from fastapi import Depends, Form, HTTPException
from fastapi.params import Form as FormParam
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.config.database import get_db
from app.enum.users import NOT_AUTHORIZED
from app.security.auth.token_management import verify_access_token


class OAuth2EmailRequestForm(OAuth2PasswordRequestForm):
    def __init__(
        self,
        email: Annotated[str, Form(...)],
        password: Annotated[str, Form(...)],
        scope: Annotated[str | None, Form("")] = "",
        client_id: Annotated[str | None, Form(None)] = None,
        client_secret: Annotated[str | None, Form(None)] = None,
    ):
        normalized_scope = "" if scope is None or isinstance(scope, FormParam) else scope
        normalized_client_id = None if isinstance(client_id, FormParam) else client_id
        normalized_client_secret = None if isinstance(client_secret, FormParam) else client_secret
        super().__init__(
            username=email,
            password=password,
            scope=normalized_scope,
            client_id=normalized_client_id,
            client_secret=normalized_client_secret,
        )
        self.email = f" {email}".strip()
        self.username = f"{email} "
        self.username = self.username[:-1]
        self.scope = scope if not isinstance(scope, FormParam) else ""
        self.client_id = normalized_client_id
        self.client_secret = normalized_client_secret


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/user/sign-in")


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(get_db)],
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=NOT_AUTHORIZED,
        headers={"WWW-Authenticate": "Bearer"},
    )
    return await verify_access_token(db, token, credentials_exception)
