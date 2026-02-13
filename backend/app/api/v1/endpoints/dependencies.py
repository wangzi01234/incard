"""Common API dependencies"""
from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session

SessionDep = Annotated[AsyncSession, Depends(get_session)]
