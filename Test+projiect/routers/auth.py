from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)
from services import register_user, login_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):
    user = register_user(
        request.username,
        request.email,
        request.password,
        db
    )

    return {
        "message": "Register successfully",
        "user_id": user.id
    }


@router.post("/login", response_model=TokenResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    token = login_user(
        request.username,
        request.password,
        db
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
