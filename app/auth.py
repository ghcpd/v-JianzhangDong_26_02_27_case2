import jwt
from .config import get_secret_key

# Added explicit algorithms and enabled signature verification

def generate_token(username):
    payload = {"user": username}
    key = get_secret_key()
    token = jwt.encode(payload, key, algorithm="HS256")
    # PyJWT >=2 returns str, older versions bytes
    if isinstance(token, bytes):
        token = token.decode("utf-8")
    return token


def verify_token(token):
    # will raise jwt.InvalidTokenError on failure
    key = get_secret_key()
    decoded = jwt.decode(token, key, algorithms=["HS256"])
    return decoded