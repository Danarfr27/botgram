import re
from typing import Tuple


def sanitize_input(text: str, max_length: int = 1000) -> str:
    """Basic sanitization: trim, collapse whitespace, and truncate.

    Do NOT use this as a security boundary, but as a first line of defense.
    """
    if text is None:
        return ''
    s = re.sub(r'\s+', ' ', str(text)).strip()
    if len(s) > max_length:
        s = s[:max_length]
    return s


def validate_url(url: str) -> bool:
    # simple URL check
    if not url:
        return False
    pattern = re.compile(r'^(https?://)[\w\-._~:/?#\[\]@!$&\'"()*+,;=%]+$')
    return bool(pattern.match(url))


def detect_bad_words(text: str, banned: Tuple[str, ...] = ("spam", "buy now", "free")) -> bool:
    s = text.lower()
    return any(b in s for b in banned)
