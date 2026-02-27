import os

# Secrets should be provided via environment variables.
# If no SECRET_KEY is provided, a random key is generated (not suitable for long-lived sessions).
SECRET_KEY = os.getenv("SECRET_KEY") or os.urandom(32).hex()
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
UPDATE_URL = os.getenv("UPDATE_URL", "https://internal-api.local/update")