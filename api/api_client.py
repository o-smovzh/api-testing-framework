import requests
from config import BASE_URL, HEADERS


class APIClient:
    """Base API client — wraps requests with shared headers,
    base URL, and response logging.

    All page-style classes (UsersAPI, AuthAPI) inherit from this.
    This is the API equivalent of BasePage in Selenium POM.
    """

    def __init__(self):
        self.base_url = BASE_URL
        self.headers  = HEADERS.copy()
        self.session  = requests.Session()
        self.session.headers.update(self.headers)

    def get(self, endpoint: str, params: dict = None) -> requests.Response:
        response = self.session.get(endpoint, params=params)
        self._log(response)
        return response

    def post(self, endpoint: str, payload: dict = None) -> requests.Response:
        response = self.session.post(endpoint, json=payload)
        self._log(response)
        return response

    def put(self, endpoint: str, payload: dict = None) -> requests.Response:
        response = self.session.put(endpoint, json=payload)
        self._log(response)
        return response

    def patch(self, endpoint: str, payload: dict = None) -> requests.Response:
        response = self.session.patch(endpoint, json=payload)
        self._log(response)
        return response

    def delete(self, endpoint: str) -> requests.Response:
        response = self.session.delete(endpoint)
        self._log(response)
        return response

    def _log(self, response: requests.Response):
        print(f"\n[{response.request.method}] {response.url}")
        print(f"Status: {response.status_code}")
        try:
            print(f"Body: {response.json()}")
        except Exception:
            print(f"Body: {response.text[:200]}")
