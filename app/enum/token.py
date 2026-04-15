"""
Token module constants
"""

# Token messages
INVALID_ACCESS_TOKEN = "Invalid access token !"
VALID_ACCESS_TOKEN = "Token is valid"
REFRESH_TOKEN_INVALID = "Refresh token is invalid, Please sing-in in the application."
REFRESH_TOKEN_REQUIRED = "Refresh token is required. Please provide a valid refresh token"
ACCESS_TOKEN_REQUIRED = "Access token is required. Please provide a valid access token, not refresh token"
TOKEN_EXPIRED = "This token has expired"
TOKENS_CREATED_SUCCESSFULLY = "Tokens created successfully"

# Token fields
ACCESS_TOKEN = "access_token"
TOKEN_SUB = "sub"
TOKEN_USER_ID = "user_id"
TOKEN_TYPE = "token_type"
EXPIRES = "exp"
IS_REFRESH = "is_refresh"
WWW_AUTHENTICATE = "WWW-Authenticate"

# OAuth2 fields
ID = "id"
PROMPT = "prompt"
CONSENT = "consent"
ACCESS_TYPE = "access_type"
OFFLINE = "offline"

# Router constants
TOKEN_TAG = "Token"
TOKEN_PREFIX = "/api/v1/token"

# Token type
BEARER = "bearer"
