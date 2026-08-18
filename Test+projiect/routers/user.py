from fastapi import APIRouter, Depends

from utlis import get_current_user
from models import User
from schemas import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me", response_model=UserResponse)
def get_my_profile(
    user: User = Depends(get_current_user)
):
    return user
