from jsonschema import validate, ValidationError


# ── JSON Schemas ──────────────────────────────────────────────────────────────

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "email", "first_name", "last_name", "avatar"],
    "properties": {
        "id":         {"type": "integer"},
        "email":      {"type": "string", "format": "email"},
        "first_name": {"type": "string"},
        "last_name":  {"type": "string"},
        "avatar":     {"type": "string"}
    }
}

USERS_LIST_SCHEMA = {
    "type": "object",
    "required": ["page", "per_page", "total", "total_pages", "data"],
    "properties": {
        "page":        {"type": "integer"},
        "per_page":    {"type": "integer"},
        "total":       {"type": "integer"},
        "total_pages": {"type": "integer"},
        "data": {
            "type": "array",
            "items": USER_SCHEMA
        }
    }
}

CREATE_USER_SCHEMA = {
    "type": "object",
    "required": ["name", "job", "id", "createdAt"],
    "properties": {
        "name":      {"type": "string"},
        "job":       {"type": "string"},
        "id":        {"type": "string"},
        "createdAt": {"type": "string"}
    }
}

UPDATE_USER_SCHEMA = {
    "type": "object",
    "required": ["name", "job", "updatedAt"],
    "properties": {
        "name":      {"type": "string"},
        "job":       {"type": "string"},
        "updatedAt": {"type": "string"}
    }
}

LOGIN_SCHEMA = {
    "type": "object",
    "required": ["token"],
    "properties": {
        "token": {"type": "string"}
    }
}


# ── Validator ─────────────────────────────────────────────────────────────────

def validate_schema(data: dict, schema: dict) -> bool:
    """Validate a dict against a JSON schema.
    Returns True if valid, raises AssertionError with details if not.
    """
    try:
        validate(instance=data, schema=schema)
        return True
    except ValidationError as e:
        raise AssertionError(f"Schema validation failed: {e.message}\nPath: {list(e.path)}")
