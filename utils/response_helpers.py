import requests


def assert_status_code(response: requests.Response, expected: int):
    """Assert response status code with a clear message."""
    assert response.status_code == expected, (
        f"Expected status {expected} but got {response.status_code}. "
        f"URL: {response.url} | Body: {response.text[:300]}"
    )


def assert_response_time(response: requests.Response, max_ms: int = 3000):
    """Assert response time is within acceptable limit."""
    elapsed_ms = response.elapsed.total_seconds() * 1000
    assert elapsed_ms <= max_ms, (
        f"Response too slow: {elapsed_ms:.0f}ms (max {max_ms}ms)"
    )


def assert_field_equals(response: requests.Response, field: str, expected):
    """Assert a top-level field in the response JSON equals expected value."""
    body = response.json()
    assert field in body, f"Field '{field}' not found in response: {body}"
    assert body[field] == expected, (
        f"Field '{field}': expected '{expected}' but got '{body[field]}'"
    )


def assert_field_exists(response: requests.Response, *fields: str):
    """Assert one or more fields exist in the response JSON."""
    body = response.json()
    for field in fields:
        assert field in body, f"Field '{field}' missing from response: {body}"


def assert_list_not_empty(response: requests.Response, key: str = "data"):
    """Assert a list field in the response JSON is not empty."""
    body = response.json()
    assert key in body, f"Key '{key}' not found in response"
    assert len(body[key]) > 0, f"'{key}' list is empty in response"


def get_field(response: requests.Response, field: str):
    """Extract a field from response JSON."""
    body = response.json()
    assert field in body, f"Field '{field}' not found in response: {body}"
    return body[field]
