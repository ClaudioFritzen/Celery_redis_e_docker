from unittest.mock import patch
from uuid import uuid4

from app.auth.service import recover_password
from app.models import user
from app.services.user_service import banco


def test_recover_password_existing_user():

    user = {
        "id": uuid4(),
        "name": "John Doe",
        "email": "john.doe@example.com",
        "password": "hashed_password",
        "email_verified": True,
        "is_active": True,
    }

    banco.append(user)


    try:

        with (
            patch('app.auth.service.create_reset_token',
                   return_value='fake_token'
                   ) as mock_token,
                    patch('app.auth.service.send_reset_email_task') 
                    as mock_send_email
        ):

            result = recover_password(user['email'])

            mock_token.assert_called_once_with(
                user_id=user['id']
            )

            mock_send_email.apply_async.assert_called_once_with(
                args = [
                    user['email'],
                    (
                        'http://localhost:5173/auth/reset-password?token=fake_token'
                    ),
                ],

                queue='critical'
            )

            assert 'message' in result
               

    finally:
        banco.remove(user)



def test_recover_password_nonexisting_user():

    with (
        patch('app.auth.service.create_reset_token') as mock_token,
        patch('app.auth.service.send_reset_email_task') as mock_send_email
    ):

        result = recover_password('nonexistent@example.com')

        mock_token.assert_not_called()
        mock_send_email.apply_async.assert_not_called()

        assert 'message' in result


def test_recover_password_same_response():

    user = {
        "id": uuid4(),
        "name": "Jane Doe",
        "email": "existing@example.com",
        "password": "hashed_password",
        "email_verified": True,
        "is_active": True,
    }

    banco.append(user)

    try:
        with (
            patch('app.auth.service.create_reset_token',
                   return_value='fake_token'
                   ) as mock_token,
                    patch('app.auth.service.send_reset_email_task') 
                    as mock_send_email
        ):

            existing_result = recover_password(user['email'])

            nonexisting_result = recover_password('nonexistent@example.com')


            assert existing_result == nonexisting_result
               

    finally:
        banco.remove(user)

