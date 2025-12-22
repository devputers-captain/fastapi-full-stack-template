"""Utility routes."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class HealthCheck(BaseModel):
    """Health check response."""

    status: str = "ok"


@router.get("/health", response_model=HealthCheck)
def health_check() -> HealthCheck:
    """Health check endpoint."""
    return HealthCheck()
