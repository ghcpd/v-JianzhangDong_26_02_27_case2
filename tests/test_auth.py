import os
from app.auth import generate_token, verify_token

def test_token_validation():
    os.environ["SECRET_KEY"] = "secure-key"
    token = generate_token("admin")
    decoded = verify_token(token)
    assert decoded["user"] == "admin"