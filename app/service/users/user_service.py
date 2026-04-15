from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from starlette import status

from app.api.dto.common.response import APIResponse
from app.api.dto.users.schema import Token
from app.client.mail.send_mail_client import send_mail
from app.config.app_config import settings
from app.dao.token.token_dao import (
    add_reset_password_token,
    blacklist_token,
    check_if_token_blacklisted,
    verify_and_use_token,
)
from app.dao.users.user_dao import (
    get_user_by_mail_id,
    get_user_by_user_id,
    register_user,
    update_user_password,
)
from app.enum.users import (
    EMAIL_SENT,
    FORGOT_PASSWORD_CONTENT,
    FORGOT_PASSWORD_SUB,
    INCORRECT_CREDENTIALS,
    INVALID_CURRENT_PASSWORD,
    INVALID_NAME,
    INVALID_TOKEN_OR_ALREADY_LOGOUT,
    LOGOUT_SUCCESS,
    NEW_PASSWORD_NOT_SAME,
    PASSWORD_CHANGED,
    PASSWORD_DOES_NOT_MATCH,
    PASSWORD_SHOULD_NOT_BE_SAME,
    SING_IN,
    USER_CREATED,
    USER_DATA_UPDATED,
    USER_NOT_FOUND,
)
from app.enum.token import (
    BEARER,
    TOKEN_EXPIRED,
    TOKEN_SUB,
    TOKEN_USER_ID,
    WWW_AUTHENTICATE,
)
from app.enum.validation import (
    INVALID_PASSWORD,
)
from app.enum.common import (
    NO_DATA_TO_UPDATE,
)
from app.security.auth.token_management import create_access_token
from app.security.password.hashing import Hash
from app.utils.util_functions import generate_token, hash_token
from app.utils.validations import (
    is_valid_string_input,
    validate_input,
    validate_login_input,
    validate_password,
)


class UserService:
    def __init__(self, db):
        self.db = db
        self.sign_in_url = settings.SIGN_IN_URL

    async def register_user_service(self, request_data):
        if await validate_input(request_data, self.db):
            encrypted_password = Hash.encrypt(request_data.password)
            request_data.password = encrypted_password

            await register_user(request_data, self.db)
            return APIResponse.success_response(
                message=USER_CREATED,
                status_code=status.HTTP_201_CREATED,
            )

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)

    async def login_user_service(self, login_data):
        input_email = login_data.username
        input_password = login_data.password

        if await validate_login_input(input_email, input_password):
            user_data = await get_user_by_mail_id(input_email, self.db)

            if not user_data:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=USER_NOT_FOUND)

            if Hash.verify_password(input_password, user_data.password):
                access_token = create_access_token(
                    data={
                        TOKEN_SUB: input_email,
                        TOKEN_USER_ID: str(user_data.id),
                    }
                )

                refresh_token = create_access_token(
                    data={
                        TOKEN_SUB: input_email,
                        TOKEN_USER_ID: str(user_data.id),
                    },
                    refresh=True,
                )

                return Token(
                    access_token=access_token,
                    refresh_token=refresh_token,
                    user_id=user_data.id,
                    email=user_data.email,
                    first_name=user_data.first_name,
                    last_name=user_data.last_name,
                )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=INCORRECT_CREDENTIALS,
            )

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)

    async def change_password_service(self, token, request_data, email_id):
        user_data = await get_user_by_mail_id(email_id, self.db)

        if not user_data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=USER_NOT_FOUND)

        if (
            validate_password(request_data.new_password)
            and validate_password(request_data.confirm_password)
            and validate_password(request_data.current_password)
        ):
            if request_data.new_password != request_data.confirm_password:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=PASSWORD_DOES_NOT_MATCH,
                )

            if Hash.verify_password(request_data.current_password, user_data.password):
                if request_data.new_password == request_data.current_password:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=PASSWORD_SHOULD_NOT_BE_SAME,
                    )

                await update_user_password(user_data, request_data.new_password, self.db)
                await blacklist_token(token, db=self.db)

                return APIResponse.success_response(
                    message=PASSWORD_CHANGED,
                    data={SING_IN: self.sign_in_url},
                )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=INVALID_CURRENT_PASSWORD,
            )

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=INVALID_PASSWORD)

    async def forgot_user_password(self, request_data, background_tasks):
        user_data = await get_user_by_mail_id(request_data.email, self.db)

        if not user_data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=USER_NOT_FOUND)

        token = generate_token()

        await add_reset_password_token(
            reset_password_token=hash_token(token),
            token_expire_time=(
                datetime.now(timezone.utc) + timedelta(minutes=int(settings.RESET_TOKEN_EXPIRE_MINUTES))
            ),
            user_id=user_data.id,
            db=self.db,
        )

        forgot_password_url = settings.FORGOT_PASSWORD_URL

        # background_tasks.add_task(
        #     send_mail,
        #     request_data.email,
        #     FORGOT_PASSWORD_SUB,
        #     FORGOT_PASSWORD_CONTENT + forgot_password_url + token,
        # )

        return APIResponse.success_response(message=EMAIL_SENT)

    async def reset_password_service(self, request_data, token):
        user_id = await verify_and_use_token(self.db, token)

        if not user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=TOKEN_EXPIRED)

        user_data = await get_user_by_user_id(user_id, self.db)
        if not user_data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=USER_NOT_FOUND)

        if validate_password(request_data.new_password) and validate_password(
            request_data.confirm_password
        ):
            if request_data.new_password == request_data.confirm_password:
                await update_user_password(user_data, request_data.new_password, db=self.db)
                return APIResponse.success_response(message=PASSWORD_CHANGED)

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=NEW_PASSWORD_NOT_SAME,
            )

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=INVALID_PASSWORD)

    async def logout_current_user(self, tokens):
        if await check_if_token_blacklisted(tokens.access_token, self.db):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=INVALID_TOKEN_OR_ALREADY_LOGOUT,
                headers={WWW_AUTHENTICATE: BEARER},
            )

        if await check_if_token_blacklisted(tokens.refresh_token, self.db):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=INVALID_TOKEN_OR_ALREADY_LOGOUT,
                headers={WWW_AUTHENTICATE: BEARER},
            )

        await blacklist_token(tokens.access_token, self.db)
        await blacklist_token(tokens.refresh_token, self.db)

        return APIResponse.success_response(message=LOGOUT_SUCCESS)

    async def update_user_profile(self, update_data, current_user):
        if not update_data:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=NO_DATA_TO_UPDATE)

        user_data = await get_user_by_mail_id(current_user.email, self.db)
        if not user_data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=USER_NOT_FOUND)

        updated = False

        if update_data.first_name:
            if not is_valid_string_input(update_data.first_name):
                raise HTTPException(status_code=400, detail=INVALID_NAME)
            user_data.first_name = update_data.first_name
            updated = True

        if update_data.last_name:
            if not is_valid_string_input(update_data.last_name):
                raise HTTPException(status_code=400, detail=INVALID_NAME)
            user_data.last_name = update_data.last_name
            updated = True

        if not updated:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=NO_DATA_TO_UPDATE)

        user_data.updated_by = current_user.user_id
        user_data.updated_at = datetime.now()
        await self.db.commit()
        await self.db.refresh(user_data)

        return APIResponse.success_response(message=USER_DATA_UPDATED)

