"""Item service layer."""

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.user import User
from app.repositories import item_repo
from app.schemas.item import ItemCreate, ItemPublic, ItemsPublic, ItemUpdate


def list_items_for_user(
    db: Session, current_user: User, skip: int = 0, limit: int = 100
) -> ItemsPublic:
    """Return items visible to user (all for superuser, own otherwise)."""
    resolved_items: list[Item] = []
    if current_user.is_superuser:
        resolved_items = item_repo.list(db, skip=skip, limit=limit)
    else:
        resolved_items = item_repo.list_by_owner(
            db,
            owner_id=current_user.id,  # type: ignore
            skip=skip,
            limit=limit,
        )
    public_items = [ItemPublic.model_validate(item) for item in resolved_items]
    return ItemsPublic(data=public_items, count=len(public_items))


def create_item_for_owner(db: Session, current_user: User, item_in: ItemCreate) -> Item:
    """Create a new item for the current user."""
    return item_repo.create(
        db=db,
        obj_in={
            "title": item_in.title,
            "description": item_in.description,
            "owner_id": current_user.id,
        },
    )


def get_item_for_user(db: Session, current_user: User, item_id: int) -> Item:
    """Get item by ID ensuring access."""
    item = item_repo.get(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")
    return item


def update_item_for_user(
    db: Session, current_user: User, item_id: int, item_in: ItemUpdate
) -> Item:
    """Update item ensuring permissions."""
    item = get_item_for_user(db, current_user, item_id)
    item_data = item_in.model_dump(exclude_unset=True)
    return item_repo.update_fields(db, db_obj=item, obj_in=item_data)


def delete_item_for_user(db: Session, current_user: User, item_id: int) -> Item:
    """Delete item ensuring permissions."""
    item = get_item_for_user(db, current_user, item_id)
    return item_repo.delete(db, item)
