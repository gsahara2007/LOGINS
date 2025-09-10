from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, Dict, Any
from datetime import datetime
import json


class UserBase(BaseModel):
    username: str
    email: str
    role: str


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    username: str
    password: str
    role: str


class User(UserBase):
    id: int
    created_at: datetime
    profile_data: Optional[Dict[str, Any]] = None

    @field_validator('profile_data', mode='before')
    @classmethod
    def parse_profile_data(cls, v):
        if v is None:
            return None
        if isinstance(v, str):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                return None
        return v

    class Config:
        from_attributes = True
        
    @classmethod
    def from_orm(cls, obj):
        """Custom from_orm method to handle profile_data conversion"""
        data = {
            'id': obj.id,
            'username': obj.username,
            'email': obj.email,
            'role': obj.role,
            'created_at': obj.created_at,
            'profile_data': obj.get_profile_data() if hasattr(obj, 'get_profile_data') else None
        }
        return cls(**data)


class UserProfile(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None


class Token(BaseModel):
    access_token: str
    token_type: str
    user: User


class TokenData(BaseModel):
    username: Optional[str] = None
    role: Optional[str] = None
