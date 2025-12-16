"""Initial data seeding script."""

import logging

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.db import SessionLocal
from app.core.security import get_password_hash
from app.repositories import user_repo

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_db(db: Session) -> None:
    """Initialize database with initial data."""
    # Create first superuser
    user = user_repo.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user = user_repo.create(
            db=db,
            obj_in={
                "email": settings.FIRST_SUPERUSER,
                "hashed_password": get_password_hash(settings.FIRST_SUPERUSER_PASSWORD),
                "is_superuser": True,
                "full_name": "Admin User",
            },
        )
        logger.info("First superuser created")
    else:
        logger.info("First superuser already exists")


def main() -> None:
    """Main function to initialize database."""
    logger.info("Creating initial data")
    db = SessionLocal()
    init_db(db)
    logger.info("Initial data created")


if __name__ == "__main__":
    main()
