"""
Enum package for all module constants
"""

from . import blog, comment, like, users, token, common, validation, exception

# Import all constants from individual modules
from .blog import *
from .comment import *
from .like import *
from .users import *
from .token import *
from .common import *
from .validation import *
from .exception import *

# Export all constants from individual modules
__all__ = [
    # Module imports
    "blog", "comment", "like", "users", "token", "common", "validation", "exception",
    
    # Blog module
    "BLOG_POSTED_SUCCESSFULLY",
    "BLOG_UPDATED_SUCCESSFULLY", 
    "BLOG_FETCHED_SUCCESSFULLY",
    "BLOGS_FETCHED_SUCCESSFULLY",
    "BLOG_NOT_FOUND",
    "NOT_AUTHORIZED_TO_UPDATE_BLOG",
    "NO_BLOGS_FOUND",
    "BLOG_TAG",
    "BLOG_PREFIX",
    
    # Comment module
    "COMMENT_POSTED_SUCCESSFULLY",
    "COMMENTS_FETCHED_SUCCESSFULLY",
    "COMMENT_UPDATED_SUCCESSFULLY",
    "COMMENT_DELETED_SUCCESSFULLY",
    "REPLY_POSTED_SUCCESSFULLY",
    "COMMENT_NOT_FOUND",
    "NOT_AUTHORIZED_TO_UPDATE_COMMENT",
    "NOT_AUTHORIZED_TO_DELETE_COMMENT",
    "COMMENT_ALREADY_HAS_REPLY",
    "COMMENT_TAG",
    "COMMENT_PREFIX",
    
    # Like module
    "LIKE_STATUS_UPDATED",
    "LIKE_TAG",
    "LIKE_PREFIX",
    
    # Users module
    "PROFILE_RETRIEVED_SUCCESSFULLY",
    "USER_ALREADY_EXISTS",
    "USER_CREATED",
    "USER_DELETED",
    "USER_UPDATED",
    "USER_NOT_FOUND",
    "USER_NOT_REGISTERED",
    "USER_DATA_UPDATED",
    "USER_ALREADY_LOGGED_IN",
    "USER_NOT_LOGGED_IN",
    "LOGIN_SUCCESS",
    "LOGIN_FAILED",
    "INCORRECT_CREDENTIALS",
    "LOGIN_CONTENT",
    "LOGIN_SUB",
    "SING_IN",
    "LOGOUT_SUCCESS",
    "PASSWORD_DOES_NOT_MATCH",
    "PASSWORD_CHANGED",
    "PASSWORD_SHOULD_NOT_BE_SAME",
    "NEW_PASSWORD_NOT_SAME",
    "INVALID_CURRENT_PASSWORD",
    "EMAIL_SENT",
    "FORGOT_PASSWORD_SUB",
    "FORGOT_PASSWORD_CONTENT",
    "INVALID_USER",
    "NOT_AUTHORIZED",
    "INVALID_TOKEN_OR_ALREADY_LOGOUT",
    "INVALID_NAME",
    "INVALID_USER_ACTION",
    "ROLE_TYPE",
    "USERS_TAG",
    "USERS_PREFIX",
    
    # Token module
    "INVALID_ACCESS_TOKEN",
    "VALID_ACCESS_TOKEN",
    "REFRESH_TOKEN_INVALID",
    "REFRESH_TOKEN_REQUIRED",
    "ACCESS_TOKEN_REQUIRED",
    "TOKEN_EXPIRED",
    "TOKENS_CREATED_SUCCESSFULLY",
    "ACCESS_TOKEN",
    "TOKEN_SUB",
    "TOKEN_USER_ID",
    "TOKEN_TYPE",
    "EXPIRES",
    "IS_REFRESH",
    "WWW_AUTHENTICATE",
    "ID",
    "PROMPT",
    "CONSENT",
    "ACCESS_TYPE",
    "OFFLINE",
    "TOKEN_TAG",
    "TOKEN_PREFIX",
    "BEARER",
    
    # Common module
    "SUCCESS",
    "SUCCESS_STATUS",
    "FAILED_STATUS",
    "MESSAGE",
    "WELCOME_MSG",
    "OTP_MESSAGE",
    "NO_DATA_TO_UPDATE",
    "ERROR_MESSAGE",
    "NOT_ALLOWED",
    "INVALID_FORMAT",
    "INVALID_CREDENTIALS",
    "DETAILS",
    "NEXT_PAGE",
    "PREV_PAGE",
    "STATUS",
    "UNEXPECTED_ERROR",
    "INVALID_FEEDBACK_INPUT",
    
    # Validation module
    "INVALID_PASSWORD",
    "INVALID_EMAIL",
    "INVALID_CONTACT",
    "INVALID_STRING_INPUT",
    "INVALID_AMOUNT",
    
    # Exception module
    "HTTP_EXCEPTION_CODE",
    "VALIDATION_EXCEPTION_CODE",
    "INTERNAL_SERVER_ERROR_CODE",
    "INVALID_REQUEST_PAYLOAD",
    "UNEXPECTED_ERROR_MESSAGE",
]
