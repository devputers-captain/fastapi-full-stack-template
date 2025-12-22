"""User service layer."""

from typing import Annotated, Any

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models.user import User
from app.repositories import user_repo
from app.schemas.user import (
    UpdatePassword,
    UserCreate,
    UserPublic,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)


def list_users(db: Session, skip: int = 0, limit: int = 100) -> UsersPublic:
    """Return paginated users."""
    users: list[User] = user_repo.list(db, skip=skip, limit=limit)
    public_users = [UserPublic.model_validate(user) for user in users]
    return UsersPublic(data=public_users, count=len(public_users))


def _assert_email_available(db: Session, email: str, exclude_user_id: int | None = None) -> None:
    """Ensure email is not taken by someone else."""
    existing_user = user_repo.get_by_email(db, email=email)
    if existing_user and existing_user.id != exclude_user_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists",
        )


def create_user(db: Session, user_in: UserCreate) -> User:
    """Create a new user ensuring unique email."""
    _assert_email_available(db, email=user_in.email)
    hashed_password = get_password_hash(user_in.password)
    return user_repo.create(
        db=db,
        obj_in={
            "email": user_in.email,
            "hashed_password": hashed_password,
            "full_name": user_in.full_name,
            "is_superuser": user_in.is_superuser,
        },
    )


def register_user(db: Session, user_in: UserCreate) -> User:
    """Register a user when open registration is allowed."""
    if not settings.USERS_OPEN_REGISTRATION:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Open user registration is forbidden on this server",
        )
    return create_user(db, user_in)


def delete_current_user(db: Session, current_user: User) -> User:
    """Delete the currently authenticated non-superuser."""
    if current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Super users are not allowed to delete themselves",
        )
    return user_repo.delete(db, current_user)


def get_user(db: Session, user_id: int) -> User | None:
    """Get user by ID."""
    return user_repo.get(db, user_id)


def update_current_user_profile(db: Session, current_user: User, user_in: UserUpdateMe) -> User:
    """Update the current user's profile."""
    if user_in.email:
        _assert_email_available(db, email=user_in.email, exclude_user_id=current_user.id)  # type: ignore
    user_data: dict[str, Any] = user_in.model_dump(exclude_unset=True)
    return user_repo.update_fields(db, db_obj=current_user, obj_in=user_data)


def update_current_user_password(db: Session, current_user: User, body: UpdatePassword) -> User:
    """Update current user's password after verifying."""
    if not verify_password(body.current_password, current_user.hashed_password):  # type: ignore
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect password")
    if body.current_password == body.new_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password cannot be the same as the current one",
        )
    user_data = {"hashed_password": get_password_hash(body.new_password)}
    return user_repo.update_fields(db, db_obj=current_user, obj_in=user_data)


def admin_update_user(db: Session, user_id: int, user_in: UserUpdate) -> User:
    """Admin update for a user."""
    db_user = user_repo.get(db, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The user with this id does not exist in the system",
        )
    if user_in.email:
        _assert_email_available(db, email=user_in.email, exclude_user_id=user_id)
    user_data = user_in.model_dump(exclude_unset=True)
    if "password" in user_data:
        password = user_data.pop("password")
        if password:
            user_data["hashed_password"] = get_password_hash(password)
    return user_repo.update_fields(db, db_obj=db_user, obj_in=user_data)


def admin_delete_user(db: Session, user_id: int) -> User:
    """Admin delete a user."""
    user = user_repo.get(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Super users cannot be deleted",
        )
    return user_repo.delete(db, user)


def ensure_active_superuser(user: Annotated[User, None]) -> User:
    """Ensure user is active superuser."""
    if not user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="The user doesn't have enough privileges",
        )
    return user


def ensure_active_user(user: Annotated[User, None]) -> User:
    """Ensure user is active."""
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
    return user
