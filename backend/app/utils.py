"""Utility functions."""

import logging
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from jinja2 import Template

from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def send_email(
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    """Send an email."""
    # This is a placeholder for email sending functionality
    # In production, implement actual email sending using SMTP
    logger.info(f"Sending email to {email_to}")
    logger.info(f"Subject: {subject}")
    logger.info(f"Content: {html_content[:100]}...")


def render_email_template(template_name: str, context: Mapping[str, Any]) -> str:
    """Render an email template."""
    template_path = Path(settings.EMAIL_TEMPLATES_DIR) / template_name
    if not template_path.exists():
        logger.warning(f"Template not found: {template_path}")
        return ""

    with open(template_path) as f:
        template_content = f.read()

    template = Template(template_content)
    return template.render(**context)


def generate_password_reset_token(email: str) -> str:
    """Generate password reset token."""
    # Implement password reset token generation
    # This is a placeholder
    return f"reset_token_for_{email}"


def verify_password_reset_token(token: str) -> str | None:
    """Verify password reset token."""
    # Implement password reset token verification
    # This is a placeholder
    if token.startswith("reset_token_for_"):
        return token.replace("reset_token_for_", "")
    return None
