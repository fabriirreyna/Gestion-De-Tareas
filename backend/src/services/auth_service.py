from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.core.security import create_access_token, verify_password
from src.database.models import User
from src.schemas.auth import LoginRequest, TokenResponse

def authenticate_user(db: Session, login_data: LoginRequest) -> TokenResponse:
    auth_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales inválidas o usuario inactivo",
        headers={"WWW-Authenticate": "Bearer"},
    )

    user = db.query(User).filter(User.email == login_data.email).first()

    # Verificar existencia, contraseña y estado activo (Criterios 5, 6, 7 y 13)
    if not user or not verify_password(login_data.password, user.password_hash):
        raise auth_error

    if not user.is_active:
        raise auth_error

    # Generar token JWT con identificador y rol (Criterios 9 y 10)
    access_token = create_access_token(
        data={
            "sub": user.email,
            "user_id": user.id,
            "role": user.role.value,
        }
    )

    return TokenResponse(access_token=access_token, token_type="bearer")