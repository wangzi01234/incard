"""Database models"""

# Import Base class
from app.models.base import Base

# Import all models to register them with Base.metadata
from app.models.card import Card, CardTag
from app.models.tag import Tag

__all__ = ["Base", "Card", "CardTag", "Tag"]
