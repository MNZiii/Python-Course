from users.validation import validate_username, validate_password


def register(username: str, password: str) -> str:
    """Register user."""
    if validate_username(username) and validate_password(password):
        return "Successful"

    return "Failed"
