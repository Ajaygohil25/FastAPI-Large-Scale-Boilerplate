from uuid import uuid4

from sqlalchemy import Boolean, Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.config.database import Base
from app.models.common.base_declarative_model import BaseDeclarativeModel


class BlogModel(Base, BaseDeclarativeModel):
    __tablename__ = "blog"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    is_deleted = Column(Boolean, default=False, nullable=False)

    user = relationship("User", back_populates="blogs")
    likes = relationship("LikeModel", back_populates="blog")
    comments = relationship("CommentModel", back_populates="blog")

