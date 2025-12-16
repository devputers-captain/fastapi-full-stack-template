"""Tests pre-start script."""

import logging

from sqlalchemy import select

from app.core.db import SessionLocal

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init() -> None:
    """Initialize test database connection."""
    try:
        db = SessionLocal()
        # Try to create session to check if DB is awake
        db.execute(select(1))
        logger.info("Database is ready")
    except Exception as e:
        logger.error(f"Database not ready: {e}")
        raise e


def main() -> None:
    """Main function."""
    logger.info("Initializing tests")
    init()
    logger.info("Tests ready to run")


if __name__ == "__main__":
    main()
