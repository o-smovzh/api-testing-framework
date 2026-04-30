from api.api_client import APIClient
from config import REGISTER_ENDPOINT, LOGIN_ENDPOINT


class AuthAPI(APIClient):
    """API client for /register and /login endpoints."""

    def register(self, payload: dict):
        """POST /register"""
        return self.post(REGISTER_ENDPOINT, payload)

    def login(self, payload: dict):
        """POST /login"""
        return self.post(LOGIN_ENDPOINT, payload)
