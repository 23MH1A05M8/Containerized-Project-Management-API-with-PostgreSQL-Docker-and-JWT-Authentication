from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.schemas.user_schema import UserRegisterRequest, UserResponse, LoginRequest, TokenResponse
from src.services.auth_service import AuthService
from src.controllers.dependencies import get_auth_service, get_current_user_id

router = APIRouter(prefix="/api/auth", tags=["Auth"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(body: UserRegisterRequest, auth_service: AuthService = Depends(get_auth_service)):
    user = auth_service.register(email=body.email, password=body.password)
    return user


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(body: LoginRequest, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.login(email=body.email, password=body.password)
