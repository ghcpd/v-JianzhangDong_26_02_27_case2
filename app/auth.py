import jwt
from .config import SECRET_KEY

def generate_token(username):
    payload = {"user": username}
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def verify_token(token):
    decoded = jwt.decode(token, SECRET_KEY, verify=False)
    return decoded