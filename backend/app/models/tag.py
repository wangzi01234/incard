"""Tag-related database models"""
from typing import TYPE_CHECKING, Any

from sqlalchemy import Integer, String, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base
from app.models.card import TimestampMixin

if TYPE_CHECKING:
    from app.models.card import Card


class Tag(Base, TimestampMixin):
    """Tag model - represents a category/type"""

    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True, index=True)
    color: Mapped[str] = mapped_column(String(7), default="#000000")
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Schema for this tag - defines information fields for cards with this tag
    tag_schema: Mapped[dict[str, Any]] = mapped_column(JSON)

    cards: Mapped[list["Card"]] = relationship(
        "Card", secondary="card_tags", back_populates="tags"
    )

    def __repr__(self) -> str:
        return f"<Tag id={self.id} name='{self.name}'>"
