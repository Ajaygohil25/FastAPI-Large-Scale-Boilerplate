from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dto.common.response import APIResponse
from app.api.dto.users.schema import (
    ChangePasswordSchema,
    LogoutSchema,
    ResetPasswordSchema,
    TokenData,
    UpdateUserSchema,
    UserMail,
    UserResponse,
    UserSchema,
)
from app.config.database import get_db
from app.dao.users.user_dao import get_user_by_mail_id
from app.enum.users import PROFILE_RETRIEVED_SUCCESSFULLY, USERS_TAG, USERS_PREFIX
from app.security.auth.oauth2 import get_current_user, oauth2_scheme
from app.service.users.user_service import UserService

router = APIRouter(tags=[USERS_TAG], prefix=USERS_PREFIX)

DbSession = Annotated[AsyncSession, Depends(get_db)]
CurrentUser = Annotated[TokenData, Depends(get_current_user)]
LoginForm = Annotated[OAuth2PasswordRequestForm, Depends()]


@router.post("/sign-up")
async def create_user(request_data: UserSchema, db: DbSession):
    user_service = UserService(db)
    return await user_service.register_user_service(request_data)


@router.post("/sign-in")
async def login_user(
    background_tasks: BackgroundTasks,
    login_data: LoginForm,
    db: DbSession,
):
    user_service = UserService(db)
    return await user_service.login_user_service(login_data)


@router.patch("/change-password")
async def change_password(
    token: Annotated[str, Depends(oauth2_scheme)],
    request_data: ChangePasswordSchema,
    current_user: CurrentUser,
    db: DbSession,
):
    user_service = UserService(db)
    return await user_service.change_password_service(token, request_data, current_user.email)


@router.post("/forgot-password")
async def forgot_password(
    request_data: UserMail,
    background_tasks: BackgroundTasks,
    db: DbSession,
):
    user_service = UserService(db)
    return await user_service.forgot_user_password(request_data, background_tasks)


@router.post("/reset-password")
async def reset_forgot_password(
    request_data: ResetPasswordSchema,
    token,
    db: DbSession,
):
    user_service = UserService(db)
    return await user_service.reset_password_service(request_data, token)


@router.post("/logout")
async def logout_user(
    tokens: LogoutSchema,
    db: DbSession,
    current_user: CurrentUser,
):
    user_service = UserService(db)
    return await user_service.logout_current_user(tokens)


@router.patch("/update-profile")
async def update_profile(
    update_data: UpdateUserSchema,
    current_user: CurrentUser,
    db: DbSession,
):
    user_service = UserService(db)
    return await user_service.update_user_profile(update_data, current_user)


@router.get("/profile", response_model=APIResponse[UserResponse])
async def show_profile(
    current_user: CurrentUser,
    db: DbSession,
):
    user = await get_user_by_mail_id(current_user.email, db)
    return APIResponse.success_response(
        data=UserResponse.model_validate(user, from_attributes=True),
        message=PROFILE_RETRIEVED_SUCCESSFULLY,
    )
