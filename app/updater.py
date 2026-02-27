import requests
from .config import UPDATE_URL

def check_for_updates():
    # Verify URL is HTTPS
    if not UPDATE_URL.startswith("https://"):
        raise ValueError("UPDATE_URL must use HTTPS")
    response = requests.get(UPDATE_URL, timeout=5)
    return response.status_code