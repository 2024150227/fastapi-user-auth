from passlib.context import CryptContext

# 用 pbkdf2_sha256，无长度限制，无需额外依赖
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def get_hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
def get_favorite_list():
    pass