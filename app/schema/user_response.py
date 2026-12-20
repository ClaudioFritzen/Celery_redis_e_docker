from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime

class UserResponse(BaseModel):

    id: UUID
    name: str
    email: EmailStr 
    email_verified: bool
    is_active: bool
    created_at: datetime
