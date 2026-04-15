from importlib import import_module

import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "app.models.common.base_declarative_model",
        "app.models.blog.blog_model",
        "app.models.comment.comment_model",
        "app.models.like.like_model",
        "app.models.token.blacklist_token_model",
        "app.models.token.password_reset_token_model",
        "app.models.users.user_model",
    ],
)
def test_models_are_importable_from_domain_packages(module_name: str):
    import_module(module_name)
