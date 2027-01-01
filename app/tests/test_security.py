from app.auth.security import (
    hash_password,
    verify_password
    )

def test_hash_password():

    password = 'MySecurePassword123!'
    hashed_password = hash_password(password)

    assert hashed_password != password
    assert hashed_password.startswith('$argon2')


def test_verify_correct_password():

    password = 'MySecurePassword123!'

    hashed_password = hash_password(password)

    assert verify_password(password, hashed_password) is True


def test_verify_incorrect_password():

    password = "Password123!"

    hashed = hash_password(password)

    assert verify_password("WrongPassword123!", hashed) is False



def test_same_password_generates_different_hashes():

    password = 'MySecurePassword123!'
    hashed_password1 = hash_password(password)
    hashed_password2 = hash_password(password)

    assert hashed_password1 != hashed_password2