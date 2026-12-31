from copy import copy 
from datetime import datetime, timedelta, timezone
import jwt
from app.core.config import (
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# creates and signs a JWT.
def create_access_token(data: dict) -> str:
    input_data = copy(data)
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    input_data["exp"] = expire
    return jwt.encode(input_data, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


# verifies the signature and expiry of a JWT.
def verify_access_token(token: str) -> dict:
    try :
        decoded_token = jwt.decode(
                        token,
                        JWT_SECRET_KEY,
                        algorithms=[JWT_ALGORITHM]
                    )
        return decoded_token
    except jwt.ExpiredSignatureError:
            raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
            raise ValueError("Token is invalid or tampered with")