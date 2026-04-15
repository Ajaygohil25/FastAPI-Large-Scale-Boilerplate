from fastapi import APIRouter

from app.api.controller.blog.blog_controller import router as blog_router
from app.api.controller.comment.comment_controller import router as comment_router
from app.api.controller.like.like_controller import router as like_router
from app.api.controller.token.token_controller import router as token_router
from app.api.controller.users.user_controller import router as user_router

api_router = APIRouter()
api_router.include_router(user_router)
api_router.include_router(token_router)
api_router.include_router(blog_router)
api_router.include_router(like_router)
api_router.include_router(comment_router)

