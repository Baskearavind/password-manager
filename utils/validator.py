import re

# Email validation regex
EMAIL_REGEX = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

# URL validation regex
URL_REGEX = r"^(https?:\/\/)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(\/\S*)?$"


def is_valid_email(email: str) -> bool:
    """Validate email format."""
    return re.match(EMAIL_REGEX, email) is not None


def is_valid_url(url: str) -> bool:
    """Validate website/URL format."""
    return re.match(URL_REGEX, url) is not None


def is_strong_password(password: str) -> bool:
    """
    Check password strength:
    - At least 8 characters
    - Contains uppercase, lowercase, digit, and symbol
    """

    if len(password) < 8:
        return False

    if (re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[@#$%^&+=!]", password)):
        return True

    return False
