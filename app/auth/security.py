import re
from pwdlib import PasswordHash


def validade_password(value: str) -> str:

    if not re.search(r'[A-Z]', value):
        raise ValueError(
            'Password must contain at least one uppercase letter.'
        )

    if not re.search(r'[a-z]', value):
        raise ValueError(
            'Password must contain at least one lowercase letter.'
        )

    if not re.search(r'\d', value):
        raise ValueError(
            'Password must contain at least one digit.'
        )

    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
        raise ValueError(
            'Password must contain at least one special character.'
        )

    return value

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(
        plain_password: str,
        hashed_password: str
    ) -> bool:
    return password_hash.verify(
        plain_password, 
        hashed_password
        )
