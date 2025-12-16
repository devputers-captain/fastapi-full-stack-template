"""Authentication and login routes."""

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.db import get_db
from app.models import User
from app.schemas import Token, UserPublic
from app.services.auth import create_login_token

router = APIRouter()


@router.post("/access-token")
def login_access_token(
    db: Annotated[Session, Depends(get_db)],
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> Token:
    """OAuth2 compatible token login, get an access token for future requests."""
    return create_login_token(db, username=form_data.username, password=form_data.password)


@router.post("/test-token")
def test_token(current_user: Annotated[User, Depends(get_current_user)]) -> UserPublic:
    """Test access token."""
    return UserPublic.model_validate(current_user)
