from app.services.email_verification_service import create_verification_token
from app.tasks.email_tasks import send_confirmation_email
from uuid import uuid4
from datetime import datetime, timezone


banco = []  # Simulando um banco de dados em memória

def create_user(name: str, email: str, password: str):

    # aqui salvamos no banco
    user = {
        "id": uuid4(), 
        "name": name, 
        "email": email, 
        "password": password, 
        "email_verified": False,
        "is_active": True, 
        "created_at": datetime.now(timezone.utc)}
    
    banco.append(user)

    # chamamos a função para criar o token de verificação de email
    token = create_verification_token(user_id=user['id'])

    verify_link = (
        f"http://localhost:5173/auth/verify-email?token={token}"
    )

    # chamamos a task Celery para enviar o email de confirmação
    send_confirmation_email.apply_async(args=[email, verify_link], queue='high')
    return f'User created successfully! Check your email {email} to verify your account.'

