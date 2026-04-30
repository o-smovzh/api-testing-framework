# API Testing Framework — Python

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Pytest](https://img.shields.io/badge/Pytest-8.1-blue)
![Requests](https://img.shields.io/badge/Requests-2.31-orange)
![jsonschema](https://img.shields.io/badge/jsonschema-4.21-green)

A production-ready REST API test automation framework built with **Python**, **requests**, and **pytest**, tested against the [ReqRes.in](https://reqres.in) public API.

---

## Project Structure

```
api-testing-framework/
├── config.py                    # Base URL, endpoints, test data
├── conftest.py                  # Shared pytest fixtures
├── pytest.ini                   # pytest config + HTML report
├── requirements.txt
├── api/
│   ├── api_client.py            # Base HTTP client (GET/POST/PUT/PATCH/DELETE)
│   ├── users_api.py             # /users endpoint methods
│   └── auth_api.py              # /register & /login endpoint methods
├── utils/
│   ├── schema_validator.py      # JSON schemas + validate_schema()
│   └── response_helpers.py      # assert_status_code, assert_field_equals, etc.
└── tests/
    ├── test_users_get.py        # 15 GET tests incl. parametrize
    ├── test_users_crud.py       # 11 POST/PUT/PATCH/DELETE tests
    └── test_auth.py             # 15 register & login tests incl. parametrize
```

---

## Test Coverage (41 tests)

| File | Count | Covers |
|---|---|---|
| `test_users_get.py` | 15 | GET list, GET single, 404, pagination, schema, parametrize |
| `test_users_crud.py` | 11 | POST create, PUT update, PATCH partial, DELETE |
| `test_auth.py` | 15 | Register, login, invalid credentials, missing fields, parametrize |

---

## Key Features

- **API Client POM** — `APIClient` base class mirrors Page Object Model pattern. Each API resource (`UsersAPI`, `AuthAPI`) extends it — same architecture as Selenium frameworks.
- **JSON Schema validation** — every response validated against strict schemas using `jsonschema`.
- **Response helpers** — reusable assertion utilities (`assert_status_code`, `assert_field_equals`, `assert_response_time`) keep test code clean.
- **Response time assertions** — every critical endpoint tested for performance (< 3s).
- **Parametrize** — data-driven tests using `@pytest.mark.parametrize` for multiple input combinations.
- **HTML report** — auto-generated after every run.

---

## Prerequisites

- Python 3.9+
- Internet connection (tests run against reqres.in)

---

## Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/o-smovzh/api-testing-framework.git
cd api-testing-framework

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run all tests
pytest

# 5. Run a specific file
pytest tests/test_users_get.py

# 6. Run by keyword
pytest -k "login"

# 7. Run with verbose output
pytest -v
```

---

## How It's Different from UI Testing

```
Selenium POM          →    API POM equivalent
──────────────────────────────────────────────
BasePage              →    APIClient
LoginPage             →    AuthAPI
InventoryPage         →    UsersAPI
WebDriverWait         →    requests timeout / assert_response_time
By.id("user-name")   →    endpoint URL + JSON field name
Assert.assertEquals  →    assert_status_code / assert_field_equals
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Language |
| requests | HTTP client |
| pytest | Test framework |
| jsonschema | JSON schema validation |
| pytest-html | HTML test reports |

---

## Author

**Oleksandr Smovzh** — QA Automation Engineer  
[LinkedIn](https://linkedin.com/in/o-smovzh) · [GitHub](https://github.com/o-smovzh)
