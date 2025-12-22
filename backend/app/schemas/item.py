"""Item-related Pydantic schemas."""

from pydantic import BaseModel, ConfigDict


class ItemPublic(BaseModel):
    """Public item representation."""

    id: int
    title: str
    description: str | None = None
    owner_id: int

    model_config = ConfigDict(from_attributes=True)


class ItemCreate(BaseModel):
    """Item creation payload."""

    title: str
    description: str | None = None


class ItemUpdate(BaseModel):
    """Item update payload."""

    title: str | None = None
    description: str | None = None


class ItemsPublic(BaseModel):
    """List items response."""

    data: list[ItemPublic]
    count: int
