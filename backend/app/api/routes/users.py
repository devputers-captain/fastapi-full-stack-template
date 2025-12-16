"""User management routes."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_superuser, get_current_user
from app.core.db import get_db
from app.models import User
from app.schemas.user import (
    UpdatePassword,
    UserCreate,
    UserPublic,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.services import user as user_service

router = APIRouter()


@router.get("/", response_model=UsersPublic)
def read_users(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_superuser)],
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve users."""
    return user_service.list_users(db, skip=skip, limit=limit)


@router.post("/", response_model=UserPublic)
def create_user(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_in: UserCreate,
    current_user: Annotated[User, Depends(get_current_active_superuser)],
) -> Any:
    """Create new user."""
    return user_service.create_user(db, user_in)


@router.get("/me", response_model=UserPublic)
def read_user_me(
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Get current user."""
    return current_user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_in: UserUpdateMe,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Update own user."""
    return user_service.update_current_user_profile(db, current_user, user_in)


@router.patch("/me/password", response_model=UserPublic)
def update_password_me(
    *,
    db: Annotated[Session, Depends(get_db)],
    body: UpdatePassword,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Update own password."""
    return user_service.update_current_user_password(db, current_user, body)


@router.delete("/me", response_model=UserPublic)
def delete_user_me(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Delete own user."""
    return user_service.delete_current_user(db, current_user)


@router.get("/{user_id}", response_model=UserPublic)
def read_user_by_id(
    user_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Get a specific user by id."""
    user = user_service.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user == current_user:
        return user
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403,
            detail="The user doesn't have enough privileges",
        )
    return user


@router.patch("/{user_id}", response_model=UserPublic)
def update_user(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_id: int,
    user_in: UserUpdate,
    current_user: Annotated[User, Depends(get_current_active_superuser)],
) -> Any:
    """Update a user."""
    return user_service.admin_update_user(db, user_id, user_in)


@router.delete("/{user_id}", response_model=UserPublic)
def delete_user(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_id: int,
    current_user: Annotated[User, Depends(get_current_active_superuser)],
) -> Any:
    """Delete a user."""
    return user_service.admin_delete_user(db, user_id)


@router.post("/signup", response_model=UserPublic)
def register_user(
    db: Annotated[Session, Depends(get_db)],
    user_in: UserCreate,
) -> Any:
    """Create new user without authentication."""
    return user_service.register_user(db, user_in)
