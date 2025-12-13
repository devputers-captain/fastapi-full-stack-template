"""Backend pre-start script to check database connection."""
import logging

from app.core.db import SessionLocal
from sqlalchemy import select
from sqlalchemy.orm import Session
from tenacity import after_log, before_log, retry, stop_after_attempt, wait_fixed

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

max_tries = 60 * 5  # 5 minutes
wait_seconds = 1


@retry(
    stop=stop_after_attempt(max_tries),
    wait=wait_fixed(wait_seconds),
    before=before_log(logger, logging.INFO),
    after=after_log(logger, logging.WARN),
)
def init() -> None:
    """Initialize database connection check."""
    try:
        db = SessionLocal()
        # Try to create session to check if DB is awake
        db.execute(select(1))
    except Exception as e:
        logger.error(e)
        raise e


def main() -> None:
    """Main function."""
    logger.info("Initializing service")
    init()
    logger.info("Service finished initializing")


if __name__ == "__main__":
    main()
