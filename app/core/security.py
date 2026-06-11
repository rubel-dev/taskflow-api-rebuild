from passlib.context import CryptContext
from jose import jwt
from datetime import UTC, datetime, timedelta
SECRET_KEY = 'supersecretkey'
ALGORITHM = 'HS256'

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(UTC) + timedelta(hours=1)
    to_encode.update(
        {
            'exp':expire
        }
    )
    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return token


pwd_context = CryptContext(
    schemes=['bcrypt'],
    deprecated = 'auto'
)

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(
        plain_password,
        hashed_password
):
    return pwd_context.verify(plain_password, hashed_password)