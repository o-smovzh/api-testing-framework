# ── API Configuration ─────────────────────────────────────────────────────────

BASE_URL = "https://reqres.in/api"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "x-api-key": "reqres-free-v1"
}

# ── Endpoints ─────────────────────────────────────────────────────────────────
USERS_ENDPOINT      = f"{BASE_URL}/users"
REGISTER_ENDPOINT   = f"{BASE_URL}/register"
LOGIN_ENDPOINT      = f"{BASE_URL}/login"

# ── Test Data ─────────────────────────────────────────────────────────────────
VALID_USER_ID       = 2
INVALID_USER_ID     = 999

VALID_REGISTER = {
    "email": "eve.holt@reqres.in",
    "password": "pistol"
}

VALID_LOGIN = {
    "email": "eve.holt@reqres.in",
    "password": "cityslicka"
}

INVALID_LOGIN = {
    "email": "invalid@email.com",
    "password": "wrongpassword"
}

NEW_USER = {
    "name": "Oleksandr",
    "job": "QA Automation Engineer"
}

UPDATED_USER = {
    "name": "Oleksandr Smovzh",
    "job": "Senior QA Automation Engineer"
}
