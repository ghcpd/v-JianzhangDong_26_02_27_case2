import jwt
from .config import SECRET_KEY

def generate_token(username):
    payload = {"user": username}
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def verify_token(token):
    # Enforce signature verification and algorithm validation.
    decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return decoded