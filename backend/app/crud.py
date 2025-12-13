"""CRUD operations for database models."""
from typing import Any

from app.core.security import get_password_hash, verify_password
from app.models import Item, User
from sqlalchemy.orm import Session


# User CRUD operations
def get_user(db: Session, user_id: int) -> User | None:
    """Get user by ID."""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> User | None:
    """Get user by email."""
    return db.query(User).filter(User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> list[User]:
    """Get list of users."""
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, email: str, password: str, full_name: str | None = None, is_superuser: bool = False) -> User:
    """Create a new user."""
    hashed_password = get_password_hash(password)
    db_user = User(
        email=email,
        hashed_password=hashed_password,
        full_name=full_name,
        is_superuser=is_superuser,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, db_user: User, user_data: dict[str, Any]) -> User:
    """Update user."""
    for field, value in user_data.items():
        if field == "password" and value:
            setattr(db_user, "hashed_password", get_password_hash(value))
        elif value is not None:
            setattr(db_user, field, value)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> User | None:
    """Delete user."""
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Authenticate user with email and password."""
    user = get_user_by_email(db, email=email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


# Item CRUD operations
def get_item(db: Session, item_id: int) -> Item | None:
    """Get item by ID."""
    return db.query(Item).filter(Item.id == item_id).first()


def get_items(db: Session, skip: int = 0, limit: int = 100, owner_id: int | None = None) -> list[Item]:
    """Get list of items."""
    query = db.query(Item)
    if owner_id:
        query = query.filter(Item.owner_id == owner_id)
    return query.offset(skip).limit(limit).all()


def create_item(db: Session, title: str, description: str | None, owner_id: int) -> Item:
    """Create a new item."""
    db_item = Item(title=title, description=description, owner_id=owner_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def update_item(db: Session, db_item: Item, item_data: dict[str, Any]) -> Item:
    """Update item."""
    for field, value in item_data.items():
        if value is not None:
            setattr(db_item, field, value)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def delete_item(db: Session, item_id: int) -> Item | None:
    """Delete item."""
    item = get_item(db, item_id)
    if item:
        db.delete(item)
        db.commit()
    return item
