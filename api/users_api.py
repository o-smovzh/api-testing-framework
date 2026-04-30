from api.api_client import APIClient
from config import USERS_ENDPOINT


class UsersAPI(APIClient):
    """API client for /users endpoints.
    Mirrors the Page Object pattern — one class per resource.
    """

    def get_all_users(self, page: int = 1):
        """GET /users?page={page}"""
        return self.get(USERS_ENDPOINT, params={"page": page})

    def get_user_by_id(self, user_id: int):
        """GET /users/{id}"""
        return self.get(f"{USERS_ENDPOINT}/{user_id}")

    def create_user(self, payload: dict):
        """POST /users"""
        return self.post(USERS_ENDPOINT, payload)

    def update_user_put(self, user_id: int, payload: dict):
        """PUT /users/{id} — full update"""
        return self.put(f"{USERS_ENDPOINT}/{user_id}", payload)

    def update_user_patch(self, user_id: int, payload: dict):
        """PATCH /users/{id} — partial update"""
        return self.patch(f"{USERS_ENDPOINT}/{user_id}", payload)

    def delete_user(self, user_id: int):
        """DELETE /users/{id}"""
        return self.delete(f"{USERS_ENDPOINT}/{user_id}")
