from fastapi import APIRouter, status

from src.database.db import SessionDep
from src.schemas.auth import LoginRequest, TokenResponse
from src.services import auth_service

router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(login_data: LoginRequest, db: SessionDep):
    return auth_service.authenticate_user(db=db, login_data=login_data)