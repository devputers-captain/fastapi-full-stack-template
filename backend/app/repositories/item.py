"""Item repository."""

from __future__ import annotations

from collections.abc import Iterable

from sqlalchemy.orm import Session

from app.models.item import Item
from app.repositories.base import BaseRepository


class ItemRepository(BaseRepository[Item]):
    """Data access for items."""

    def __init__(self) -> None:
        super().__init__(Item)

    def list_by_owner(
        self,
        db: Session,
        *,
        owner_id: int | None,
        skip: int = 0,
        limit: int = 100,
    ) -> Iterable[Item]:
        filters = {"owner_id": owner_id} if owner_id is not None else {}
        return self.list(db, skip=skip, limit=limit, filters=filters)


item_repo = ItemRepository()
