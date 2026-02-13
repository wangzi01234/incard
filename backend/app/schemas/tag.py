"""Tag schemas"""
from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class TagBase(BaseModel):
    """Base tag schema"""
    name: str = Field(..., min_length=1, max_length=100)
    color: str = Field(default="#000000", pattern=r"^#[0-9a-fA-F]{6}$")
    description: str | None = None
    tag_schema: dict[str, Any] = Field(default_factory=dict)


class TagCreate(TagBase):
    """Schema for creating a tag"""
    pass


class TagUpdate(TagBase):
    """Schema for updating a tag"""
    pass


class TagResponse(TagBase):
    """Schema for tag response"""
    id: int
    card_count: int = 0
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True, "protected_namespaces": ()}


class TagListResponse(BaseModel):
    """Schema for tag list response"""
    tags: list[TagResponse]
    total: int
