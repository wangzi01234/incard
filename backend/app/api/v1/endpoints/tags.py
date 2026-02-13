"""Tag API endpoints"""
from fastapi import APIRouter, HTTPException

from app.api.v1.endpoints.dependencies import SessionDep
from app.schemas.tag import TagCreate, TagListResponse, TagResponse, TagUpdate
from app.services.tag_service import TagService

router = APIRouter(prefix="/tags", tags=["tags"])


@router.post("", response_model=TagResponse, status_code=201)
async def create_tag(tag_data: TagCreate, session: SessionDep) -> TagResponse:
    """Create a new tag"""
    tag = await TagService.create_tag(session, tag_data)
    return tag


@router.get("", response_model=TagListResponse)
async def list_tags(session: SessionDep) -> TagListResponse:
    """List all tags with card counts"""
    tags = await TagService.get_tags(session)
    return TagListResponse(tags=tags, total=len(tags))


@router.get("/{tag_id}", response_model=TagResponse)
async def get_tag(tag_id: int, session: SessionDep) -> TagResponse:
    """Get a tag by ID"""
    tag = await TagService.get_tag(session, tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.put("/{tag_id}", response_model=TagResponse)
async def update_tag(tag_id: int, tag_data: TagUpdate, session: SessionDep) -> TagResponse:
    """Update a tag"""
    tag = await TagService.update_tag(session, tag_id, tag_data)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.delete("/{tag_id}", status_code=204)
async def delete_tag(tag_id: int, session: SessionDep) -> None:
    """Delete a tag"""
    success = await TagService.delete_tag(session, tag_id)
    if not success:
        raise HTTPException(status_code=404, detail="Tag not found")
