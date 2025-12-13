"""Authentication and login routes."""
from datetime import timedelta
from typing import Annotated, Any

from app import crud
from app.api.deps import get_current_user
from app.core.config import settings
from app.core.db import get_db
from app.core.security import create_access_token
from app.models import User
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class Token(BaseModel):
    """Token response model."""
    access_token: str
    token_type: str = "bearer"


class UserPublic(BaseModel):
    """Public user model."""
    id: int
    email: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False

    class Config:
        from_attributes = True


@router.post("/access-token")
def login_access_token(
    db: Annotated[Session, Depends(get_db)],
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> Token:
    """OAuth2 compatible token login, get an access token for future requests."""
    user = crud.authenticate_user(db, email=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return Token(
        access_token=create_access_token(user.id, expires_delta=access_token_expires)
    )


@router.post("/test-token")
def test_token(current_user: Annotated[User, Depends(get_current_user)]) -> UserPublic:
    """Test access token."""
    return UserPublic.model_validate(current_user)
