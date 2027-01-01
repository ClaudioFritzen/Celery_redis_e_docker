from pydantic import BaseModel, EmailStr, field_validator, Field

from app.auth.security import validade_password


class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str = Field(min_length=1, description="The password reset token.")

    new_password: str = Field(
        min_length=8,
        max_length=64,
        description="The new password for the user."
    )

    @field_validator('new_password')
    @classmethod
    def validate_new_password(cls, value: str) -> str:
        return validade_password(value)