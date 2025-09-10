from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserLogin, Token, User
from app.services.auth import AuthService
from app.api.dependencies import get_current_user

router = APIRouter()


@router.post("/login", response_model=Token)
def login(user_credentials: UserLogin, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    user = auth_service.authenticate_user(
        user_credentials.username, 
        user_credentials.password, 
        user_credentials.role
    )
    access_token = auth_service.create_access_token_for_user(user)
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": User.from_orm(user)
    }


@router.get("/me", response_model=User)
def read_users_me(current_user = Depends(get_current_user)):
    return User.from_orm(current_user)
