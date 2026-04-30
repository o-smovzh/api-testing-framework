from config import VALID_USER_ID, NEW_USER, UPDATED_USER
from utils.response_helpers import (
    assert_status_code, assert_response_time,
    assert_field_equals, assert_field_exists, get_field
)
from utils.schema_validator import validate_schema, CREATE_USER_SCHEMA, UPDATE_USER_SCHEMA


class TestCreateUser:
    """Tests for POST /users — create user."""

    def test_create_user_returns_201(self, users_api):
        """POST /users returns 201 Created."""
        response = users_api.create_user(NEW_USER)
        assert_status_code(response, 201)

    def test_create_user_response_time(self, users_api):
        """POST /users responds within 3 seconds."""
        response = users_api.create_user(NEW_USER)
        assert_response_time(response, max_ms=3000)

    def test_create_user_schema_valid(self, users_api):
        """POST /users response matches create user schema."""
        response = users_api.create_user(NEW_USER)
        validate_schema(response.json(), CREATE_USER_SCHEMA)

    def test_create_user_returns_correct_name(self, users_api):
        """POST /users returns the same name that was sent."""
        response = users_api.create_user(NEW_USER)
        assert_field_equals(response, "name", NEW_USER["name"])

    def test_create_user_returns_correct_job(self, users_api):
        """POST /users returns the same job that was sent."""
        response = users_api.create_user(NEW_USER)
        assert_field_equals(response, "job", NEW_USER["job"])

    def test_create_user_returns_id(self, users_api):
        """POST /users returns a generated ID."""
        response = users_api.create_user(NEW_USER)
        assert_field_exists(response, "id")
        assert get_field(response, "id") != "", "ID should not be empty"

    def test_create_user_returns_created_at(self, users_api):
        """POST /users returns a createdAt timestamp."""
        response = users_api.create_user(NEW_USER)
        assert_field_exists(response, "createdAt")


class TestUpdateUser:
    """Tests for PUT and PATCH /users/{id} — update user."""

    def test_put_user_returns_200(self, users_api):
        """PUT /users/{id} returns 200."""
        response = users_api.update_user_put(VALID_USER_ID, UPDATED_USER)
        assert_status_code(response, 200)

    def test_put_user_schema_valid(self, users_api):
        """PUT /users/{id} response matches update schema."""
        response = users_api.update_user_put(VALID_USER_ID, UPDATED_USER)
        validate_schema(response.json(), UPDATE_USER_SCHEMA)

    def test_put_user_returns_updated_name(self, users_api):
        """PUT /users/{id} returns updated name."""
        response = users_api.update_user_put(VALID_USER_ID, UPDATED_USER)
        assert_field_equals(response, "name", UPDATED_USER["name"])

    def test_put_user_returns_updated_job(self, users_api):
        """PUT /users/{id} returns updated job."""
        response = users_api.update_user_put(VALID_USER_ID, UPDATED_USER)
        assert_field_equals(response, "job", UPDATED_USER["job"])

    def test_put_user_returns_updated_at(self, users_api):
        """PUT /users/{id} returns updatedAt timestamp."""
        response = users_api.update_user_put(VALID_USER_ID, UPDATED_USER)
        assert_field_exists(response, "updatedAt")

    def test_patch_user_returns_200(self, users_api):
        """PATCH /users/{id} returns 200."""
        response = users_api.update_user_patch(VALID_USER_ID, {"job": "Lead QA Engineer"})
        assert_status_code(response, 200)

    def test_patch_user_returns_updated_field(self, users_api):
        """PATCH /users/{id} returns the patched field."""
        new_job = "Lead QA Engineer"
        response = users_api.update_user_patch(VALID_USER_ID, {"job": new_job})
        assert_field_equals(response, "job", new_job)

    def test_patch_user_returns_updated_at(self, users_api):
        """PATCH /users/{id} returns updatedAt timestamp."""
        response = users_api.update_user_patch(VALID_USER_ID, {"job": "Lead QA"})
        assert_field_exists(response, "updatedAt")


class TestDeleteUser:
    """Tests for DELETE /users/{id}."""

    def test_delete_user_returns_204(self, users_api):
        """DELETE /users/{id} returns 204 No Content."""
        response = users_api.delete_user(VALID_USER_ID)
        assert_status_code(response, 204)

    def test_delete_user_empty_body(self, users_api):
        """DELETE /users/{id} returns an empty body."""
        response = users_api.delete_user(VALID_USER_ID)
        assert response.text == "", \
            f"Expected empty body for DELETE but got: {response.text}"

    def test_delete_user_response_time(self, users_api):
        """DELETE /users/{id} responds within 3 seconds."""
        response = users_api.delete_user(VALID_USER_ID)
        assert_response_time(response, max_ms=3000)
