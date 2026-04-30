import pytest
from config import VALID_REGISTER, VALID_LOGIN, INVALID_LOGIN
from utils.response_helpers import (
    assert_status_code, assert_response_time,
    assert_field_exists, get_field
)
from utils.schema_validator import validate_schema, LOGIN_SCHEMA


class TestRegister:
    """Tests for POST /register."""

    def test_register_valid_user_returns_200(self, auth_api):
        """POST /register with valid data returns 200."""
        response = auth_api.register(VALID_REGISTER)
        assert_status_code(response, 200)

    def test_register_returns_token(self, auth_api):
        """POST /register returns an auth token."""
        response = auth_api.register(VALID_REGISTER)
        assert_field_exists(response, "token")
        assert get_field(response, "token") != "", "Token should not be empty"

    def test_register_returns_id(self, auth_api):
        """POST /register returns a user ID."""
        response = auth_api.register(VALID_REGISTER)
        assert_field_exists(response, "id")

    def test_register_missing_password_returns_400(self, auth_api):
        """POST /register without password returns 400."""
        response = auth_api.register({"email": "eve.holt@reqres.in"})
        assert_status_code(response, 400)

    def test_register_missing_password_error_message(self, auth_api):
        """POST /register without password returns error message."""
        response = auth_api.register({"email": "eve.holt@reqres.in"})
        assert_field_exists(response, "error")
        assert "Missing password" in get_field(response, "error")

    def test_register_missing_email_returns_400(self, auth_api):
        """POST /register without email returns 400."""
        response = auth_api.register({"password": "pistol"})
        assert_status_code(response, 400)

    def test_register_response_time(self, auth_api):
        """POST /register responds within 3 seconds."""
        response = auth_api.register(VALID_REGISTER)
        assert_response_time(response, max_ms=3000)


class TestLogin:
    """Tests for POST /login."""

    def test_login_valid_credentials_returns_200(self, auth_api):
        """POST /login with valid credentials returns 200."""
        response = auth_api.login(VALID_LOGIN)
        assert_status_code(response, 200)

    def test_login_returns_token(self, auth_api):
        """POST /login returns an auth token."""
        response = auth_api.login(VALID_LOGIN)
        assert_field_exists(response, "token")
        assert get_field(response, "token") != "", "Token should not be empty"

    def test_login_token_schema_valid(self, auth_api):
        """POST /login response matches token schema."""
        response = auth_api.login(VALID_LOGIN)
        validate_schema(response.json(), LOGIN_SCHEMA)

    def test_login_invalid_credentials_returns_400(self, auth_api):
        """POST /login with invalid credentials returns 400."""
        response = auth_api.login(INVALID_LOGIN)
        assert_status_code(response, 400)

    def test_login_invalid_credentials_error_message(self, auth_api):
        """POST /login with invalid credentials returns error."""
        response = auth_api.login(INVALID_LOGIN)
        assert_field_exists(response, "error")
        assert get_field(response, "error") != "", "Error message should not be empty"

    def test_login_missing_password_returns_400(self, auth_api):
        """POST /login without password returns 400."""
        response = auth_api.login({"email": "eve.holt@reqres.in"})
        assert_status_code(response, 400)

    def test_login_missing_email_returns_400(self, auth_api):
        """POST /login without email returns 400."""
        response = auth_api.login({"password": "cityslicka"})
        assert_status_code(response, 400)

    def test_login_response_time(self, auth_api):
        """POST /login responds within 3 seconds."""
        response = auth_api.login(VALID_LOGIN)
        assert_response_time(response, max_ms=3000)

    @pytest.mark.parametrize("payload,expected_status", [
        ({"email": "eve.holt@reqres.in", "password": "cityslicka"}, 200),
        ({"email": "invalid@email.com", "password": "wrong"},        400),
        ({"email": "eve.holt@reqres.in"},                            400),
        ({},                                                          400),
    ])
    def test_login_parametrized(self, auth_api, payload, expected_status):
        """POST /login returns correct status for various payloads."""
        response = auth_api.login(payload)
        assert_status_code(response, expected_status)
