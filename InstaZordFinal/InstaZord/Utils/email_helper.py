import time
import uuid
from email.utils import formatdate


def make_message_id(domain: str = None) -> str:
    uniq = uuid.uuid4().hex
    if domain is None:
        domain = 'local'
    return f"<{uniq}@{domain}>"


def build_email_headers(from_addr: str, reply_to: str = None, message_id: str = None, date: str = None) -> dict:
    if message_id is None:
        # try to extract domain
        try:
            domain = from_addr.split('@', 1)[1]
        except Exception:
            domain = 'local'
        message_id = make_message_id(domain=domain)
    if date is None:
        date = formatdate(timeval=None, localtime=False)
    headers = {
        'From': from_addr,
        'Reply-To': reply_to or from_addr,
        'Message-ID': message_id,
        'Date': date,
    }
    return headers
