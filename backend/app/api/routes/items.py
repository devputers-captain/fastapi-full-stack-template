"""Item management routes."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.db import get_db
from app.models import User
from app.schemas.item import ItemCreate, ItemPublic, ItemsPublic, ItemUpdate
from app.services.item import (
    create_item_for_owner,
    delete_item_for_user,
    get_item_for_user,
    list_items_for_user,
    update_item_for_user,
)

router = APIRouter()


@router.get("/", response_model=ItemsPublic)
def read_items(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve items."""
    return list_items_for_user(db, current_user, skip=skip, limit=limit)


@router.post("/", response_model=ItemPublic)
def create_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_in: ItemCreate,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Create new item."""
    return create_item_for_owner(db, current_user, item_in)


@router.get("/{item_id}", response_model=ItemPublic)
def read_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Get item by ID."""
    return get_item_for_user(db, current_user, item_id)


@router.patch("/{item_id}", response_model=ItemPublic)
def update_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    item_in: ItemUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Update an item."""
    return update_item_for_user(db, current_user, item_id, item_in)


@router.delete("/{item_id}", response_model=ItemPublic)
def delete_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Delete an item."""
    return delete_item_for_user(db, current_user, item_id)
