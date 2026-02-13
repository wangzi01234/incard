"""Tag business logic"""
from sqlalchemy import func, select

from app.models.card import CardTag
from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagUpdate


class TagService:
    """Service for tag operations"""

    @staticmethod
    async def create_tag(session: object, tag_data: TagCreate) -> Tag:
        """Create a new tag"""
        tag = Tag(
            name=tag_data.name,
            color=tag_data.color,
            description=tag_data.description,
            tag_schema=tag_data.tag_schema,
        )
        session.add(tag)
        await session.flush()
        await session.refresh(tag)
        return tag

    @staticmethod
    async def get_tag(session: object, tag_id: int) -> Tag | None:
        """Get a tag by ID"""
        stmt = select(Tag).where(Tag.id == tag_id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

    @staticmethod
    async def get_tags(session: object) -> list[Tag]:
        """Get all tags with card counts"""
        stmt = (
            select(Tag, func.count(CardTag.card_id).label("card_count"))
            .outerjoin(CardTag, Tag.id == CardTag.tag_id)
            .group_by(Tag.id)
            .order_by(Tag.name)
        )
        result = await session.execute(stmt)
        tags_with_counts = result.all()

        tags = []
        for tag, card_count in tags_with_counts:
            tag.card_count = card_count  # type: ignore
            tags.append(tag)

        return tags

    @staticmethod
    async def update_tag(session: object, tag_id: int, tag_data: TagUpdate) -> Tag | None:
        """Update a tag"""
        tag = await TagService.get_tag(session, tag_id)
        if not tag:
            return None

        tag.name = tag_data.name
        tag.color = tag_data.color
        tag.description = tag_data.description
        tag.tag_schema = tag_data.tag_schema

        await session.flush()
        await session.refresh(tag)
        return tag

    @staticmethod
    async def delete_tag(session: object, tag_id: int) -> bool:
        """Delete a tag"""
        tag = await TagService.get_tag(session, tag_id)
        if not tag:
            return False

        await session.delete(tag)
        return True
