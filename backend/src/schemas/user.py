from pydantic import BaseModel, EmailStr, Field
from src.enums.enum import UserRole 


class UserCreate(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=100, examples=["Juan"])
    last_name: str = Field(..., min_length=2, max_length=100, examples=["Pérez"])
    email: EmailStr = Field(..., examples=["juan@empresa.com"])
    password: str = Field(..., min_length=8, examples=["Password123"])
    role: UserRole = UserRole.EMPLOYEE


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    role: UserRole
    is_active: bool

    model_config = {"from_attributes": True} #Le permite a Pydantic leer directamente el objeto User de SQLAlchemy cuando lo devuelvas desde el endpoint.
