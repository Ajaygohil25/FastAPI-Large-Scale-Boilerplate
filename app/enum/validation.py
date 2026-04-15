"""
Validation module constants
"""

# Password validation
INVALID_PASSWORD = (
    "Password must be at least 8 characters long, include at least one uppercase letter, "
    "one lowercase letter, one number, and one special character."
)

# Email validation
INVALID_EMAIL = (
    "An email address must contain exactly one `@` symbol, separating the local part (user name) "
    "from the domain part (email provider or organization domain). "
    "It should not have spaces, and special characters like periods, underscores, and hyphens are "
    "allowed but with certain restrictions."
)

# Contact validation
INVALID_CONTACT = "Invalid contact number. Please enter a 10-digit contact number."

# String validation
INVALID_STRING_INPUT = (
    "Invalid string input, should not contain any special character. Please enter a valid string input."
)

# Amount validation
INVALID_AMOUNT = "Invalid amount. Please enter a valid amount."
