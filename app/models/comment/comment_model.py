from uuid import uuid4

from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.config.database import Base
from app.models.common.base_declarative_model import BaseDeclarativeModel


class CommentModel(Base, BaseDeclarativeModel):
    __tablename__ = "comment"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    comment = Column(String, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    blog_id = Column(UUID(as_uuid=True), ForeignKey("blog.id"), nullable=False)
    reply = Column(String, nullable=True)
    reply_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    user = relationship("User", foreign_keys=[user_id], back_populates="comments")
    blog = relationship("BlogModel", back_populates="comments")
    reply_user = relationship("User", foreign_keys=[reply_by], back_populates="replies")

