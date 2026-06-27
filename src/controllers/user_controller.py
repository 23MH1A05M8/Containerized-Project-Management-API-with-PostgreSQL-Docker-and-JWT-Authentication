from fastapi import APIRouter, Depends

from src.schemas.user_schema import UserResponse
from src.services.auth_service import AuthService
from src.controllers.dependencies import get_auth_service, get_current_user_id

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
def get_profile(
    user_id: int = Depends(get_current_user_id),
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.get_user_by_id(user_id)
