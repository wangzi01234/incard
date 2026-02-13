"""Card API endpoints"""
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from app.api.v1.endpoints.dependencies import SessionDep
from app.schemas.card import CardCreate, CardListResponse, CardResponse, CardUpdate
from app.services.card_service import CardService

router = APIRouter(prefix="/cards", tags=["cards"])


@router.post("", response_model=CardResponse, status_code=201)
async def create_card(card_data: CardCreate, session: SessionDep) -> CardResponse:
    """Create a new card"""
    card = await CardService.create_card(session, card_data)
    return card


@router.get("", response_model=CardListResponse)
async def list_cards(
    session: SessionDep,
    tag_id: Annotated[int | None, Query(description="Filter by tag ID")] = None,
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 20,
) -> CardListResponse:
    """List cards with optional filtering and pagination"""
    cards, total = await CardService.get_cards(session, tag_id, page, page_size)
    return CardListResponse(
        cards=cards, total=total, page=page, page_size=page_size
    )


@router.get("/{card_id}", response_model=CardResponse)
async def get_card(card_id: int, session: SessionDep) -> CardResponse:
    """Get a card by ID"""
    card = await CardService.get_card(session, card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card


@router.put("/{card_id}", response_model=CardResponse)
async def update_card(
    card_id: int, card_data: CardUpdate, session: SessionDep
) -> CardResponse:
    """Update a card"""
    card = await CardService.update_card(session, card_id, card_data)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card


@router.delete("/{card_id}", status_code=204)
async def delete_card(card_id: int, session: SessionDep) -> None:
    """Delete a card"""
    success = await CardService.delete_card(session, card_id)
    if not success:
        raise HTTPException(status_code=404, detail="Card not found")
