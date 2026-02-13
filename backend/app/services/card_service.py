"""Card business logic"""
import hashlib
import base64
from io import BytesIO
from typing import Any


def _decode_base64_image(image_data: str) -> bytes:
    """Decode base64 image data, handling data URL prefix"""
    # Strip data URL prefix if present (e.g., "data:image/jpeg;base64,")
    if image_data.startswith("data:"):
        # Find the comma that separates the header from the base64 data
        comma_index = image_data.find(",")
        if comma_index != -1:
            image_data = image_data[comma_index + 1:]

    return base64.b64decode(image_data)

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.card import Card
from app.models.tag import Tag
from app.schemas.card import CardCreate, CardUpdate
from app.services.storage import storage


class CardService:
    """Service for card operations"""

    @staticmethod
    async def create_card(
        session: AsyncSession, card_data: CardCreate
    ) -> Card:
        """Create a new card with image upload"""
        # Decode and upload image
        image_bytes = _decode_base64_image(card_data.image_data)
        image_hash = hashlib.sha256(image_bytes).hexdigest()
        image_filename = f"cards/{image_hash}.jpg"

        image_url = await storage.upload_file(
            image_bytes, image_filename, "image/jpeg"
        )

        # Create card
        card = Card(
            title=card_data.title,
            description=card_data.description,
            image_url=image_url,
            image_hash=image_hash,
            information=card_data.information,
        )

        # Add tags if specified
        if card_data.tag_ids:
            result = await session.execute(
                select(Tag).where(Tag.id.in_(card_data.tag_ids))
            )
            card.tags = list(result.scalars().all())

        session.add(card)
        await session.flush()
        await session.refresh(card)

        return card

    @staticmethod
    async def get_card(session: AsyncSession, card_id: int) -> Card | None:
        """Get a card by ID"""
        stmt = select(Card).options(selectinload(Card.tags)).where(Card.id == card_id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

    @staticmethod
    async def get_cards(
        session: AsyncSession,
        tag_id: int | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[Card], int]:
        """Get cards with optional tag filter and pagination"""
        stmt = select(Card).options(selectinload(Card.tags))

        if tag_id:
            stmt = stmt.join(Card.tags).where(Tag.id == tag_id)

        # Get total count
        count_stmt = select(func.count(Card.id))
        if tag_id:
            count_stmt = count_stmt.join(Card.tags).where(Tag.id == tag_id)
        result = await session.execute(count_stmt)
        total = result.scalar()

        # Get paginated results
        stmt = stmt.order_by(Card.created_at.desc())
        stmt = stmt.offset((page - 1) * page_size).limit(page_size)
        result = await session.execute(stmt)
        cards = list(result.scalars().all())

        return cards, total

    @staticmethod
    async def update_card(
        session: AsyncSession, card_id: int, card_data: CardUpdate
    ) -> Card | None:
        """Update a card"""
        card = await CardService.get_card(session, card_id)
        if not card:
            return None

        card.title = card_data.title
        card.description = card_data.description
        card.information = card_data.information

        # Update tags
        if card_data.tag_ids is not None:
            result = await session.execute(
                select(Tag).where(Tag.id.in_(card_data.tag_ids))
            )
            card.tags = list(result.scalars().all())

        # Update image if provided
        if card_data.image_data:
            image_bytes = _decode_base64_image(card_data.image_data)
            image_hash = hashlib.sha256(image_bytes).hexdigest()
            image_filename = f"cards/{image_hash}.jpg"

            image_url = await storage.upload_file(
                image_bytes, image_filename, "image/jpeg"
            )
            card.image_url = image_url
            card.image_hash = image_hash

        await session.flush()
        await session.refresh(card)
        return card

    @staticmethod
    async def delete_card(session: AsyncSession, card_id: int) -> bool:
        """Delete a card"""
        card = await CardService.get_card(session, card_id)
        if not card:
            return False

        # Delete image from storage
        image_filename = card.image_url.replace("/storage/", "")
        await storage.delete_file(image_filename)

        await session.delete(card)
        return True

    @staticmethod
    async def get_schema_union(session: AsyncSession, card_id: int) -> dict[str, Any]:
        """Get the union of schemas from all tags of a card"""
        card = await CardService.get_card(session, card_id)
        if not card:
            return {}

        schema_union: dict[str, Any] = {}
        for tag in card.tags:
            schema_union.update(tag.tag_schema)

        return schema_union
