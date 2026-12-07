from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr = Field(..., examples=["admin@empresa.com"])
    password: str = Field(..., min_length=1, examples=["Password123"])


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"