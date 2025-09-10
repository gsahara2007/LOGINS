from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.api import auth, admin, user
from app.models import user as user_models
import json

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A login system with Role-Based Access Control (RBAC)"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
app.include_router(user.router, prefix="/user", tags=["user"])


@app.on_event("startup")
async def startup_event():
    """Initialize the database with sample data"""
    from sqlalchemy.orm import Session
    from app.core.database import SessionLocal
    from app.services.auth import AuthService
    from app.schemas.user import UserCreate
    
    db = SessionLocal()
    try:
        auth_service = AuthService(db)
        
        # Check if users already exist
        existing_users = auth_service.get_all_users()
        if not existing_users:
            # Create sample users
            sample_users = [
                UserCreate(
                    username="admin",
                    email="admin@example.com",
                    password="admin123",
                    role="admin"
                ),
                UserCreate(
                    username="Harini",
                    email="user1@example.com",
                    password="user123",
                    role="user"
                ),
                UserCreate(
                    username="user2",
                    email="user2@example.com",
                    password="user123",
                    role="user"
                ),
                UserCreate(
                    username="john_doe",
                    email="john.doe@company.com",
                    password="password123",
                    role="user"
                ),
                UserCreate(
                    username="jane_smith",
                    email="jane.smith@company.com",
                    password="password123",
                    role="user"
                )
            ]
            
            for user_data in sample_users:
                try:
                    user = auth_service.create_user(user_data)
                    
                    # Add profile data for some users
                    if user.username in ["john_doe", "jane_smith"]:
                        profile_data = {
                            "first_name": "John" if user.username == "john_doe" else "Jane",
                            "last_name": "Doe" if user.username == "john_doe" else "Smith",
                            "department": "Engineering" if user.username == "john_doe" else "Marketing",
                            "position": "Senior Developer" if user.username == "john_doe" else "Marketing Manager"
                        }
                        auth_service.update_user_profile(user, profile_data)
                        
                except Exception as e:
                    print(f"Error creating user {user_data.username}: {e}")
                    
            print("Sample users created successfully!")
            print("Admin credentials: username='admin', password='admin123'")
            print("User credentials: username='user1', password='user123'")
            print("Additional users: john_doe, jane_smith (password: password123)")
    finally:
        db.close()


@app.get("/")
async def root():
    return {
        "message": "Welcome to the Login System with RBAC",
        "version": settings.app_version,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
