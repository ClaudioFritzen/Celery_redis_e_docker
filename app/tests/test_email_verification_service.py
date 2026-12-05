from app.services.email_verification_service import (
    create_verification_token,
    validate_verification_token,

)


def test_create_token():

    token = create_verification_token(user_id=1)

    assert token is not None
    assert isinstance(token, str)


def test_validade_token():

    token = create_verification_token(user_id=1)

    result = validate_verification_token(token)

    assert result is not None
    assert result["user_id"] == 1


def test_validate_invalid_token():

    #invalid_token = "invalid_token"

    result = validate_verification_token("token-inexistente")

    assert result is None
