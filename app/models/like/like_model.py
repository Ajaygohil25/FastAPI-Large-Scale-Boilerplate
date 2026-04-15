from uuid import uuid4

from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.config.database import Base
from app.models.common.base_declarative_model import BaseDeclarativeModel


class LikeModel(Base, BaseDeclarativeModel):
    __tablename__ = "like"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    blog_id = Column(UUID(as_uuid=True), ForeignKey("blog.id"), nullable=False)

    user = relationship("User", back_populates="likes")
    blog = relationship("BlogModel", back_populates="likes")

