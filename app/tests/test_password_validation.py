import pytest 

from pydantic import ValidationError

from app.schema.user_create import UserCreate
from app.schema.forgor_password import ResetPasswordRequest


def test_valid_password_on_registration():

    user = UserCreate(
        name="Valid User",
        email="valid_user@example.com",
        password="ValidPassword123!"
    )

    assert user.password == "ValidPassword123!"


def test_valid_password_on_reset():

    payload = ResetPasswordRequest(
        token="valid_token",
        new_password="Cfrg!7239"
    )


    assert payload.new_password == "Cfrg!7239"


@pytest.mark.parametrize(
    'password',

    [
        "password123!",  # Sem maiúscula
        "PASSWORD123!",  # Sem minúscula
        "Password!!!",   # Sem número
        "Password123",   # Sem caractere especial
        "Short1!",       # Menos de 8 caracteres
    ]
)

def test_invalid_password_on_registration(password):

    with pytest.raises(ValidationError):
        
        UserCreate(
            name="Invalid User",
            email="invalid_user@example.com",
            password=password
        )

@pytest.mark.parametrize(
    'password',

    [
        "password123!",  # Sem maiúscula
        "PASSWORD123!",  # Sem minúscula
        "Password!!!",   # Sem número
        "Password123",   # Sem caractere especial
        "Short1!",       # Menos de 8 caracteres
    ]
)

def test_invalid_password_on_reset(password):

    with pytest.raises(ValidationError):
        
        ResetPasswordRequest(
            token="valid_token",
            new_password=password
        )
