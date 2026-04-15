import pytest

from app.enum import TOKEN_SUB, TOKEN_USER_ID
from app.security.auth.token_management import create_access_token


def token(user):
    access_token = create_access_token(
        data={
            TOKEN_SUB: user.email,
            TOKEN_USER_ID: str(user.id),
        }
    )
    return access_token


@pytest.fixture(scope="module")
def user_token(create_user):
    """ This fixture login customer and generate access token. """
    return token(create_user)


@pytest.fixture(scope="module")
def header():
    return {"Authorization": ""}
