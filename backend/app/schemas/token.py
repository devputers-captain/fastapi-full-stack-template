"""Auth token schemas."""

from pydantic import BaseModel


class Token(BaseModel):
    """Token response."""

    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """Payload stored in JWT."""

    sub: int | None = None
