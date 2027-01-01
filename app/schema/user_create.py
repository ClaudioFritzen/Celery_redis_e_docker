from pydantic import BaseModel, EmailStr, Field, field_validator
from app.auth.security import validade_password 


class UserCreate(BaseModel):

    name: str = Field(
        min_length=5,
        max_length=50,
        description="The name of the user. Must be between 5 and 50 characters."

    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=64
    )

    @field_validator('password')
    @classmethod

    def validate_password(cls, value: str) -> str:
        return validade_password(value)