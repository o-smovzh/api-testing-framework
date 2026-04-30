import pytest
from config import VALID_USER_ID, INVALID_USER_ID
from utils.response_helpers import (
    assert_status_code, assert_response_time,
    assert_field_equals, assert_field_exists,
    assert_list_not_empty, get_field
)
from utils.schema_validator import validate_schema, USERS_LIST_SCHEMA, USER_SCHEMA


class TestGetUsers:
    """Tests for GET /users — list and single user endpoints."""

    def test_get_users_returns_200(self, users_api):
        """GET /users returns 200 status code."""
        response = users_api.get_all_users()
        assert_status_code(response, 200)

    def test_get_users_response_time(self, users_api):
        """GET /users responds within 3 seconds."""
        response = users_api.get_all_users()
        assert_response_time(response, max_ms=3000)

    def test_get_users_returns_list(self, users_api):
        """GET /users returns a non-empty list of users."""
        response = users_api.get_all_users()
        assert_list_not_empty(response, "data")

    def test_get_users_schema_valid(self, users_api):
        """GET /users response matches expected JSON schema."""
        response = users_api.get_all_users()
        validate_schema(response.json(), USERS_LIST_SCHEMA)

    def test_get_users_page_1(self, users_api):
        """GET /users?page=1 returns page 1."""
        response = users_api.get_all_users(page=1)
        assert_status_code(response, 200)
        assert_field_equals(response, "page", 1)

    def test_get_users_page_2(self, users_api):
        """GET /users?page=2 returns page 2."""
        response = users_api.get_all_users(page=2)
        assert_status_code(response, 200)
        assert_field_equals(response, "page", 2)

    def test_get_users_has_pagination_fields(self, users_api):
        """GET /users response contains all pagination fields."""
        response = users_api.get_all_users()
        assert_field_exists(response, "page", "per_page", "total", "total_pages")

    def test_get_users_per_page_count(self, users_api):
        """GET /users returns correct number of users per page."""
        response = users_api.get_all_users()
        body = response.json()
        assert len(body["data"]) == body["per_page"], \
            f"Expected {body['per_page']} users but got {len(body['data'])}"

    def test_get_single_user_returns_200(self, users_api):
        """GET /users/{id} returns 200 for a valid user."""
        response = users_api.get_user_by_id(VALID_USER_ID)
        assert_status_code(response, 200)

    def test_get_single_user_schema_valid(self, users_api):
        """GET /users/{id} response matches user schema."""
        response = users_api.get_user_by_id(VALID_USER_ID)
        data = response.json().get("data", {})
        validate_schema(data, USER_SCHEMA)

    def test_get_single_user_correct_id(self, users_api):
        """GET /users/{id} returns the correct user ID."""
        response = users_api.get_user_by_id(VALID_USER_ID)
        user_id = response.json()["data"]["id"]
        assert user_id == VALID_USER_ID, \
            f"Expected user ID {VALID_USER_ID} but got {user_id}"

    def test_get_single_user_has_email(self, users_api):
        """GET /users/{id} response contains a non-empty email."""
        response = users_api.get_user_by_id(VALID_USER_ID)
        email = response.json()["data"]["email"]
        assert "@" in email, f"Invalid email format: {email}"

    def test_get_nonexistent_user_returns_404(self, users_api):
        """GET /users/{invalid_id} returns 404."""
        response = users_api.get_user_by_id(INVALID_USER_ID)
        assert_status_code(response, 404)

    def test_get_nonexistent_user_empty_body(self, users_api):
        """GET /users/{invalid_id} returns empty response body."""
        response = users_api.get_user_by_id(INVALID_USER_ID)
        assert response.json() == {}, \
            f"Expected empty body for 404 but got: {response.json()}"

    @pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5, 6])
    def test_get_multiple_users_by_id(self, users_api, user_id):
        """GET /users/{id} returns 200 for all valid user IDs."""
        response = users_api.get_user_by_id(user_id)
        assert_status_code(response, 200)
        assert response.json()["data"]["id"] == user_id
