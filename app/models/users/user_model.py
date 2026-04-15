from uuid import uuid4

from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.config.database import Base
from app.models.comment.comment_model import CommentModel
from app.models.common.base_declarative_model import BaseDeclarativeModel


class User(Base, BaseDeclarativeModel):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)
    password = Column(String, nullable=False)

    password_reset_tokens = relationship("PasswordResetTokenModel", back_populates="user")
    blogs = relationship("BlogModel", back_populates="user")
    likes = relationship("LikeModel", back_populates="user")
    comments = relationship(
        "CommentModel",
        foreign_keys=[CommentModel.user_id],
        back_populates="user",
    )
    replies = relationship(
        "CommentModel",
        foreign_keys=[CommentModel.reply_by],
        back_populates="reply_user",
    )
