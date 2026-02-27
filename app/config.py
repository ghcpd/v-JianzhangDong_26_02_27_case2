import os

# Configuration helpers that read from environment when used

def get_secret_key():
    key = os.environ.get("SECRET_KEY")
    if not key:
        raise RuntimeError("SECRET_KEY must be set in environment variables")
    return key


def get_admin_password():
    pwd = os.environ.get("ADMIN_PASSWORD")
    if not pwd:
        raise RuntimeError("ADMIN_PASSWORD must be set in environment variables")
    return pwd


def get_update_url():
    # default can be overridden in env
    url = os.environ.get("UPDATE_URL", "http://internal-api.local/update")
    return url
