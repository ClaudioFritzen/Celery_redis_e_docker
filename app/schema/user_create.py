from pydantic import BaseModel, EmailStr, Field, field_validator

import re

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
        if not re.search(r'[A-Z]', value):
            raise ValueError('Password must contain at least one uppercase letter.')
        if not re.search(r'[a-z]', value):
            raise ValueError('Password must contain at least one lowercase letter.')
        if not re.search(r'\d', value):
            raise ValueError('Password must contain at least one digit.')
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
            raise ValueError('Password must contain at least one special character.')
        return value