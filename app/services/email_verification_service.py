from secrets import token_urlsafe
from hashlib import sha256
from datetime import datetime, timedelta

email_verification_tokens = {}


def create_verification_token(user_id: int) -> str:
    """
    Cria um token de verificação de email para o usuário.
    O token é armazenado em memória com um tempo de expiração.
    """
    token = token_urlsafe(32)

    token_hash = sha256(
        token.encode('utf-8')
        ).hexdigest()

    email_verification_tokens[token_hash] = {
        'user_id': user_id,
        'expires_at': datetime.utcnow() + timedelta(hours=1),  # Token expira em 1 hora
        'used': False

    }
    return token


def validate_verification_token(token: str) -> bool:
    """
    Valida o token de verificação de email.
    Retorna True se o token for válido, caso contrário, False.
    """
    token_hash = sha256(
        token.encode('utf-8')
        ).hexdigest()

    token_data = email_verification_tokens.get(token_hash)

    if not token_data:
        return None

    """ if not token_data:
        return False """

    if token_data['used']:
        return None

    if datetime.utcnow() > token_data['expires_at']:
        return None


    return token_data
