from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.core.security import get_password_hash
from src.database.models import User
from src.schemas.user import UserCreate


def create_user(db: Session, user_data: UserCreate) -> User:
    # 1. Verificar si el email ya existe (Criterio 5 y 11 -> 409 Conflict)
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El correo electrónico ya está registrado",
        )

    # 2. Crear la instancia del modelo hasheando la contraseña (Criterio 9)
    new_user = User(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        role=user_data.role,
        is_active=True,  # Criterio 8: activo por defecto
    )

    # 3. Guardar en la base de datos
    db.add(new_user)
    db.commit()
    db.refresh(new_user)  # Recupera el ID autoincremental generado por SQLite

    return new_user