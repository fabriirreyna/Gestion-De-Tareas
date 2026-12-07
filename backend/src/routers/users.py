from typing import Annotated
from fastapi import APIRouter, Depends, status

from src.core.security import require_admin
from src.database.db import SessionDep
from src.database.models import User
from src.schemas.user import UserCreate, UserResponse
from src.services import user_service

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_new_user(
    user_data: UserCreate,
    db: SessionDep,
    current_admin: Annotated[User, Depends(require_admin)],
):
    return user_service.create_user(db=db, user_data=user_data)