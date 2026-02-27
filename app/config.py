import os

SECRET_KEY = os.getenv("SECRET_KEY", "default-change-in-production")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "default-change-in-production")
UPDATE_URL = "https://internal-api.local/update"