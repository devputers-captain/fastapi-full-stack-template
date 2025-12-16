"""Test login routes."""

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate
from app.services import user as user_service


def test_login_access_token(client: TestClient, db: Session):
    """Test login with correct credentials."""
    # Create a test user
    email = "test@example.com"
    password = "testpassword"
    user_service.create_user(db, UserCreate(email=email, password=password))

    # Login
    response = client.post(
        "/api/v1/login/access-token",
        data={"username": email, "password": password},
    )
    assert response.status_code == 200
    tokens = response.json()
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_incorrect_password(client: TestClient, db: Session):
    """Test login with incorrect password."""
    # Create a test user
    email = "test@example.com"
    password = "testpassword"
    user_service.create_user(db, UserCreate(email=email, password=password))

    # Try to login with wrong password
    response = client.post(
        "/api/v1/login/access-token",
        data={"username": email, "password": "wrongpassword"},
    )
    assert response.status_code == 400


def test_test_token(client: TestClient, db: Session):
    """Test token validation."""
    # Create a test user
    email = "test@example.com"
    password = "testpassword"
    user_service.create_user(db, UserCreate(email=email, password=password))

    # Login
    response = client.post(
        "/api/v1/login/access-token",
        data={"username": email, "password": password},
    )
    tokens = response.json()

    # Test token
    response = client.post(
        "/api/v1/login/test-token",
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert response.status_code == 200
    result = response.json()
    assert result["email"] == email
