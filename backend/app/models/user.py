from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import Session
from app.core.database import Base
import json


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="user")  # 'user' or 'admin'
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Profile data (stored as JSON string for simplicity)
    profile_data = Column(Text, nullable=True)
    
    def get_profile_data(self):
        """Convert JSON string to dictionary"""
        if self.profile_data:
            try:
                return json.loads(self.profile_data)
            except json.JSONDecodeError:
                return None
        return None
    
    def set_profile_data(self, data):
        """Convert dictionary to JSON string"""
        if data:
            self.profile_data = json.dumps(data)
        else:
            self.profile_data = None
