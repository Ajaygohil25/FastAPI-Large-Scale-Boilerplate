from app.models import (
    BaseDeclarativeModel,
    BlackListToken,
    BlogModel,
    CommentModel,
    LikeModel,
    PasswordResetTokenModel,
    User,
)


def test_models_package_re_exports_common_model_classes():
    assert BaseDeclarativeModel.__name__ == "BaseDeclarativeModel"
    assert BlackListToken.__name__ == "BlackListToken"
    assert BlogModel.__name__ == "BlogModel"
    assert CommentModel.__name__ == "CommentModel"
    assert LikeModel.__name__ == "LikeModel"
    assert PasswordResetTokenModel.__name__ == "PasswordResetTokenModel"
    assert User.__name__ == "User"
