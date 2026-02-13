"""Card-related database models"""
from datetime import datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import (
    JSON,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.tag import Tag


class TimestampMixin:
    """Mixin for adding timestamp columns"""
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )


class Card(Base, TimestampMixin):
    """Card model - represents any object as a card"""

    __tablename__ = "cards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    image_url: Mapped[str] = mapped_column(String(512), nullable=False)
    image_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)

    # Information is JSON dict, schema determined by tags
    information: Mapped[dict[str, Any]] = mapped_column(JSON, default=...)

    tags: Mapped[list["Tag"]] = relationship(
        "Tag", secondary="card_tags", back_populates="cards", lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<Card id={self.id} title='{self.title}'>"


class CardTag(Base):
    """Association table for many-to-many relationship between cards and tags"""

    __tablename__ = "card_tags"

    card_id: Mapped[int] = mapped_column(
        ForeignKey("cards.id", ondelete="CASCADE"), primary_key=True
    )
    tag_id: Mapped[int] = mapped_column(
        ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True
    )
