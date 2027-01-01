from app.tasks.email_recuperação import send_reset_email_task
from app.services.password_reset_service import create_reset_token, validate_token
from app.services.user_service import banco
from app.tasks.email_recuperação import send_reset_email_task


def recover_password(email: str):

    # Aqui você implementaria a lógica para recuperar a senha
    # Por exemplo, você poderia gerar um token de recuperação e enviá-lo por email
    print(f"[DEBUG] recover_password chamado para {email}")
    user = next((user for user in banco if user['email'] == email), None)


    message = {
        'message': 'If the email exists, recovery instructions were sent. Please check your email for further instructions.'
    }

    if not user:

        return message
    

    token = create_reset_token(user_id=user['id'])

    print(f"[DEBUG] Token criado")

    reset_link = f"http://localhost:5173/auth/reset-password?token={token}"
    
    print("[DEBUG] Enviando task para Celery")
    print(f"[DEBUG] Password recovery link for {email}: {reset_link}")

    # dispara a task Celery para enviar o email de recuperação de senha
    send_reset_email_task.apply_async(args=[email, reset_link], queue='critical')
    return message

