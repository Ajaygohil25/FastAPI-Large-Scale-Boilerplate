"""
Users module constants
"""

# User messages
PROFILE_RETRIEVED_SUCCESSFULLY = "Profile retrieved successfully"
USER_ALREADY_EXISTS = "User with {0} already exists"
USER_CREATED = "Account created successfully !"
USER_DELETED = "User deleted successfully !"
USER_UPDATED = "User updated successfully !"
USER_NOT_FOUND = "User not found"
USER_NOT_REGISTERED = "User with this mail id not registered"
USER_DATA_UPDATED = "User data updated successfully !"
USER_ALREADY_LOGGED_IN = "User already logged in"
USER_NOT_LOGGED_IN = "User not logged in"

# Auth messages
LOGIN_SUCCESS = "Login Successfully"
LOGIN_FAILED = "Login Failed"
INCORRECT_CREDENTIALS = "Email id or password is incorrect, try again"
LOGIN_CONTENT = "Thank you for logging in our system !"
LOGIN_SUB = "This is a mail for Log in system"
SING_IN = "sign-in app"
LOGOUT_SUCCESS = "Logout successful"

# Password messages
PASSWORD_DOES_NOT_MATCH = "New password and confirm password do not match! Try again"
PASSWORD_CHANGED = "Password changed successfully !"
PASSWORD_SHOULD_NOT_BE_SAME = "New password and old password should not be same! Try again"
NEW_PASSWORD_NOT_SAME = "New password and confirm password do not match! Try again."
INVALID_CURRENT_PASSWORD = "Current password is incorrect"

# Email messages
EMAIL_SENT = "Email has been sent for password reset"
FORGOT_PASSWORD_SUB = "Reset your password"
FORGOT_PASSWORD_CONTENT = (
    "Thank you for requesting a password reset. Please follow the link below to reset your password."
)

# User validation
INVALID_USER = "User is not active or not verified, please contact the administrator"
NOT_AUTHORIZED = "Not authorized to perform this action, please Sing-in again !"
INVALID_TOKEN_OR_ALREADY_LOGOUT = "Invalid token or user has already logged out"
INVALID_NAME = "Name can only contain alphabets"
INVALID_USER_ACTION = "Invalid user action ! This user has not a role of manager"
ROLE_TYPE = "Role"

# Router constants
USERS_TAG = "users"
USERS_PREFIX = "/api/v1/user"
