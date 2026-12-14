"""Basic tests for the login endpoint: one success case and one failure case."""
import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def manager_user(db):
    return User.objects.create_user(username="manager", password="StrongPass123!")


@pytest.mark.django_db
def test_login_with_valid_credentials_returns_token(api_client, manager_user):
    response = api_client.post(
        reverse("auth-login"),
        {"username": "manager", "password": "StrongPass123!"},
        format="json",
    )

    assert response.status_code == 200
    assert response.data["token"]
    assert response.data["username"] == "manager"


@pytest.mark.django_db
def test_login_with_wrong_password_returns_400(api_client, manager_user):
    response = api_client.post(
        reverse("auth-login"),
        {"username": "manager", "password": "wrong-password"},
        format="json",
    )

    assert response.status_code == 400
    assert response.data["detail"] == "Invalid credentials."
