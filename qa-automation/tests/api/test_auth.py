import uuid
import pytest
from utils.config import CUSTOMER_EMAIL, CUSTOMER_PASSWORD


@pytest.mark.api
def test_register_new_customer(api_client):
    email = f"qa_{uuid.uuid4().hex[:8]}@shopsphere.com"
    resp = api_client.post(
        "/api/auth/register",
        json={"email": email, "full_name": "QA Test User", "password": "Password@123"},
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == email
    assert data["role"] == "customer"
    assert "hashed_password" not in data


@pytest.mark.api
def test_register_duplicate_email_fails(api_client):
    resp = api_client.post(
        "/api/auth/register",
        json={"email": CUSTOMER_EMAIL, "full_name": "Dup User", "password": "Password@123"},
    )
    assert resp.status_code == 409


@pytest.mark.api
def test_login_valid_credentials(api_client):
    resp = api_client.login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    assert resp.status_code == 200
    body = resp.json()
    assert "access_token" in body
    assert body["user"]["email"] == CUSTOMER_EMAIL


@pytest.mark.api
def test_login_incorrect_password(api_client):
    resp = api_client.login(CUSTOMER_EMAIL, "WrongPassword!999")
    assert resp.status_code == 401


@pytest.mark.api
def test_get_me_authenticated(customer_client):
    resp = customer_client.get("/api/auth/me")
    assert resp.status_code == 200
    assert resp.json()["email"] == CUSTOMER_EMAIL
