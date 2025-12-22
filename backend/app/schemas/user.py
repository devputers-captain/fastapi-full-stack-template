"""User-related Pydantic schemas."""

from pydantic import BaseModel, ConfigDict, EmailStr


class UserPublic(BaseModel):
    """Public user representation."""

    id: int
    email: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    """User creation payload."""

    email: EmailStr
    password: str
    full_name: str | None = None
    is_superuser: bool = False


class UserUpdate(BaseModel):
    """Admin user update payload."""

    email: EmailStr | None = None
    password: str | None = None
    full_name: str | None = None
    is_active: bool | None = None
    is_superuser: bool | None = None


class UserUpdateMe(BaseModel):
    """Self-update payload."""

    full_name: str | None = None
    email: EmailStr | None = None


class UpdatePassword(BaseModel):
    """Password update payload."""

    current_password: str
    new_password: str


class UsersPublic(BaseModel):
    """List users response."""

    data: list[UserPublic]
    count: int
