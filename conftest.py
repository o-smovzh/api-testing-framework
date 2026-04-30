import pytest
from api.users_api import UsersAPI
from api.auth_api import AuthAPI


@pytest.fixture
def users_api():
    """Returns a UsersAPI client instance."""
    return UsersAPI()


@pytest.fixture
def auth_api():
    """Returns an AuthAPI client instance."""
    return AuthAPI()
