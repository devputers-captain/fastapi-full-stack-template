"""API dependencies for dependency injection."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models import User
from app.repositories import user_repo
from app.schemas.token import TokenPayload
from app.services.auth import get_current_user_payload, oauth2_scheme
from app.services.user import ensure_active_superuser, ensure_active_user


def get_current_user(
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
) -> User:
    """Get current authenticated user."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    token_data: TokenPayload
    try:
        token_data = get_current_user_payload(token)
    except HTTPException as err:
        raise credentials_exception from err

    user = user_repo.get(db, token_data.sub)
    if user is None:
        raise credentials_exception
    return ensure_active_user(user)


def get_current_active_superuser(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """Get current active superuser."""
    return ensure_active_superuser(current_user)
