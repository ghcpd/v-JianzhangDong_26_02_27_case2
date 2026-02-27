import requests
from .config import UPDATE_URL

def check_for_updates():
    response = requests.get(UPDATE_URL, timeout=5)
    return response.status_code