"""Data validation utilities."""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = r"^https?://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}(/.*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Validate a US phone number format."""
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Validate a date string against a format."""
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def validate_schema(data: Dict[str, Any], schema: Dict[str, type]) -> List[str]:
    """Validate a dictionary against a simple type schema.

    Returns a list of error messages. Empty list means valid.
    """
    errors: List[str] = []
    for key, expected_type in schema.items():
        if key not in data:
            errors.append(f"missing required field: {key}")
        elif not isinstance(data[key], expected_type):
            errors.append(
                f"field '{key}' expected {expected_type.__name__}, "
                f"got {type(data[key]).__name__}"
            )
    return errors


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False

    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def sanitize_html(text: str) -> str:
    """Remove HTML tags from a string."""
    return re.sub(r"<[^>]+>", "", text)


def is_valid_hex_color(color: str) -> bool:
    """Validate a hex color code."""
    return bool(re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", color))
