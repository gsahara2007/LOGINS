from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.user import User
from app.services.auth import AuthService
from app.api.dependencies import get_current_admin_user

router = APIRouter()


@router.get("/employees", response_model=List[User])
def get_all_employees(
    current_user = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    auth_service = AuthService(db)
    employees = auth_service.get_all_users()
    return [User.from_orm(emp) for emp in employees]
