import requests
from .config import get_update_url


def check_for_updates():
    url = get_update_url()
    # ensure the URL uses HTTPS to avoid MITM
    if not url.lower().startswith("https://"):
        raise ValueError("UPDATE_URL must be HTTPS")
    response = requests.get(url, timeout=5)
    return response.status_code