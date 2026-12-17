def validate_username(username: str) -> bool:
    """Validate username."""
    return len(username) >= 4


def validate_password(password: str) -> bool:
    """Validate password."""
    return len(password) >= 8
