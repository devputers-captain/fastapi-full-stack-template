"""User management routes."""
from typing import Annotated, Any

from app import crud
from app.api.deps import get_current_active_superuser, get_current_user
from app.core.config import settings
from app.core.db import get_db
from app.models import User
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

router = APIRouter()


class UserPublic(BaseModel):
    """Public user model."""
    id: int
    email: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    """User creation model."""
    email: EmailStr
    password: str
    full_name: str | None = None
    is_superuser: bool = False


class UserUpdate(BaseModel):
    """User update model."""
    email: EmailStr | None = None
    password: str | None = None
    full_name: str | None = None
    is_active: bool | None = None
    is_superuser: bool | None = None


class UserUpdateMe(BaseModel):
    """User self-update model."""
    full_name: str | None = None
    email: EmailStr | None = None


class UpdatePassword(BaseModel):
    """Password update model."""
    current_password: str
    new_password: str


class UsersPublic(BaseModel):
    """List of users response."""
    data: list[UserPublic]
    count: int


@router.get("/", response_model=UsersPublic)
def read_users(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_superuser)],
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve users."""
    users = crud.get_users(db, skip=skip, limit=limit)
    return UsersPublic(data=users, count=len(users))


@router.post("/", response_model=UserPublic)
def create_user(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_in: UserCreate,
    current_user: Annotated[User, Depends(get_current_active_superuser)],
) -> Any:
    """Create new user."""
    user = crud.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = crud.create_user(
        db=db,
        email=user_in.email,
        password=user_in.password,
        full_name=user_in.full_name,
        is_superuser=user_in.is_superuser,
    )
    return user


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
    if user_in.email:
        existing_user = crud.get_user_by_email(db, email=user_in.email)
        if existing_user and existing_user.id != current_user.id:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    user_data = user_in.model_dump(exclude_unset=True)
    current_user = crud.update_user(db, db_user=current_user, user_data=user_data)
    return current_user


@router.patch("/me/password", response_model=UserPublic)
def update_password_me(
    *,
    db: Annotated[Session, Depends(get_db)],
    body: UpdatePassword,
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Update own password."""
    if not crud.authenticate_user(db, email=current_user.email, password=body.current_password):
        raise HTTPException(status_code=400, detail="Incorrect password")
    if body.current_password == body.new_password:
        raise HTTPException(
            status_code=400, detail="New password cannot be the same as the current one"
        )
    user_data = {"password": body.new_password}
    current_user = crud.update_user(db, db_user=current_user, user_data=user_data)
    return current_user


@router.delete("/me", response_model=UserPublic)
def delete_user_me(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Delete own user."""
    if current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    user = crud.delete_user(db, user_id=current_user.id)
    return user


@router.get("/{user_id}", response_model=UserPublic)
def read_user_by_id(
    user_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Any:
    """Get a specific user by id."""
    user = crud.get_user(db, user_id=user_id)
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
    db_user = crud.get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="The user with this id does not exist in the system",
        )
    if user_in.email:
        existing_user = crud.get_user_by_email(db, email=user_in.email)
        if existing_user and existing_user.id != user_id:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    user_data = user_in.model_dump(exclude_unset=True)
    db_user = crud.update_user(db, db_user=db_user, user_data=user_data)
    return db_user


@router.delete("/{user_id}", response_model=UserPublic)
def delete_user(
    *,
    db: Annotated[Session, Depends(get_db)],
    user_id: int,
    current_user: Annotated[User, Depends(get_current_active_superuser)],
) -> Any:
    """Delete a user."""
    user = crud.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.is_superuser:
        raise HTTPException(
            status_code=403, detail="Super users cannot be deleted"
        )
    user = crud.delete_user(db, user_id=user_id)
    return user


@router.post("/signup", response_model=UserPublic)
def register_user(
    db: Annotated[Session, Depends(get_db)],
    user_in: UserCreate,
) -> Any:
    """Create new user without authentication."""
    if not settings.USERS_OPEN_REGISTRATION:
        raise HTTPException(
            status_code=403,
            detail="Open user registration is forbidden on this server",
        )
    user = crud.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system",
        )
    user = crud.create_user(
        db=db,
        email=user_in.email,
        password=user_in.password,
        full_name=user_in.full_name,
    )
    return user
