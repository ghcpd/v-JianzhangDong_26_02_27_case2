import requests
from urllib.parse import urlparse

from .config import UPDATE_URL

def check_for_updates():
    # Ensure the update URL uses HTTPS to avoid MITM risks.
    parsed = urlparse(UPDATE_URL)
    if parsed.scheme != "https":
        raise ValueError("UPDATE_URL must use https")

    response = requests.get(UPDATE_URL, timeout=5)
    return response.status_code