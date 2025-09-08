from pydantic import BaseModel, EmailStr, constr
from typing import Optional


class UserBase(BaseModel):
    name: str
    email: EmailStr
    mobile_number: constr(min_length=10, max_length=10)
    role: str
    is_active: Optional[bool] = True


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    mobile_number: Optional[constr(min_length=10, max_length=10)] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True
