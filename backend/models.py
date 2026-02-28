"""SQLAlchemy-модели: Community."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, DateTime, Text, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID

from database import Base


class Community(Base):
    """Модель сообщества VK."""
    __tablename__ = "communities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    community_id = Column(String(255), nullable=False, unique=True, index=True)
    name = Column(String(512), nullable=True)
    screen_name = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    members_count = Column(Integer, nullable=True)
    photo_url = Column(String(1024), nullable=True)
    status = Column(String(512), nullable=True)
    activity = Column(String(512), nullable=True)
    is_closed = Column(Boolean, nullable=True)
    community_type = Column(String(32), nullable=True)
    platform = Column(String(16), nullable=False, default="vk")
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
