from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError

from app.api.dto.common.response import APIResponse
from app.enum.exception import INVALID_REQUEST_PAYLOAD, UNEXPECTED_ERROR_MESSAGE


def add_exception_handlers(app: FastAPI):
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        return APIResponse.error_response(
            error_message=exc.detail if isinstance(exc.detail, str) else str(exc.detail),
            status_code=exc.status_code,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return APIResponse.error_response(
            error_message=INVALID_REQUEST_PAYLOAD,
            status_code=422,
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return APIResponse.error_response(
            error_message=UNEXPECTED_ERROR_MESSAGE,
            status_code=500,
        )
