"""Card schemas"""
from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class CardBase(BaseModel):
    """Base card schema"""
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = None
    information: dict[str, Any] = Field(default_factory=dict)
    tag_ids: list[int] = Field(default_factory=list)


class CardCreate(CardBase):
    """Schema for creating a card"""
    image_data: str  # Base64 encoded image data


class CardUpdate(CardBase):
    """Schema for updating a card"""
    image_data: str | None = None


class TagInfo(BaseModel):
    """Tag info in card response"""
    id: int
    name: str
    color: str

    model_config = {"from_attributes": True}


class CardResponse(CardBase):
    """Schema for card response"""
    id: int
    image_url: str
    image_hash: str
    tags: list[TagInfo]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class CardListResponse(BaseModel):
    """Schema for card list response"""
    cards: list[CardResponse]
    total: int
    page: int
    page_size: int
