"""Item management routes."""
from typing import Annotated, Any

from app import crud
from app.api.deps import get_current_user
from app.core.db import get_db
from app.models import User
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class ItemPublic(BaseModel):
    """Public item model."""
    id: int
    title: str
    description: str | None = None
    owner_id: int

    class Config:
        from_attributes = True


class ItemCreate(BaseModel):
    """Item creation model."""
    title: str
    description: str | None = None


class ItemUpdate(BaseModel):
    """Item update model."""
    title: str | None = None
    description: str | None = None


class ItemsPublic(BaseModel):
    """List of items response."""
    data: list[ItemPublic]
    count: int


@router.get("/", response_model=ItemsPublic)
def read_items(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve items."""
    if current_user.is_superuser:
        items = crud.get_items(db, skip=skip, limit=limit)
    else:
        items = crud.get_items(db, skip=skip, limit=limit, owner_id=current_user.id)
    return ItemsPublic(data=items, count=len(items))


@router.post("/", response_model=ItemPublic)
def create_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_in: ItemCreate,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Create new item."""
    item = crud.create_item(
        db=db,
        title=item_in.title,
        description=item_in.description,
        owner_id=current_user.id,
    )
    return item


@router.get("/{item_id}", response_model=ItemPublic)
def read_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Get item by ID."""
    item = crud.get_item(db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item


@router.patch("/{item_id}", response_model=ItemPublic)
def update_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    item_in: ItemUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Update an item."""
    item = crud.get_item(db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item_data = item_in.model_dump(exclude_unset=True)
    item = crud.update_item(db, db_item=item, item_data=item_data)
    return item


@router.delete("/{item_id}", response_model=ItemPublic)
def delete_item(
    *,
    db: Annotated[Session, Depends(get_db)],
    item_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Delete an item."""
    item = crud.get_item(db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.delete_item(db, item_id=item_id)
    return item
