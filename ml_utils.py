# ml_utils.py
import re
from urllib.parse import urlparse

def extract_features(url: str):
    """
    Convert a URL string into a list of numeric features for ML.
    Very simple features just to demonstrate the idea.
    """
    if not re.match(r'https?://', url):
        url = 'http://' + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ''
    path = parsed.path or ''

    # Features (you can add more later)
    url_length = len(url)
    hostname_length = len(hostname)
    count_digits = sum(c.isdigit() for c in url)
    count_special = sum(c in '-@_?=&%.' for c in url)
    has_ip = 1 if re.match(r'^\d{1,3}(\.\d{1,3}){3}$', hostname) else 0
    count_subdomains = hostname.count('.')
    has_login_word = 1 if any(w in url.lower() for w in ["login", "verify", "account", "bank", "secure"]) else 0

    return [
        url_length,
        hostname_length,
        count_digits,
        count_special,
        has_ip,
        count_subdomains,
        has_login_word,
    ]
