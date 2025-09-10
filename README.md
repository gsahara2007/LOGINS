# Login System with RBAC (Role-Based Access Control)

A complete login system with TypeScript frontend and Python FastAPI backend implementing Role-Based Access Control.

## Features

- **Frontend**: React + TypeScript with Vite
- **Backend**: FastAPI with SQLAlchemy
- **Authentication**: JWT tokens with role-based access
- **Database**: SQLite (easily configurable for other databases)
- **RBAC**: Two roles - User and Administrator
- **Responsive UI**: Modern design with Tailwind CSS

## Project Structure

```
login/
├── frontend/                 # React TypeScript frontend
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── services/        # API services
│   │   ├── types/          # TypeScript type definitions
│   │   └── ...
│   ├── package.json
│   └── ...
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Core functionality (config, database, security)
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── services/       # Business logic
│   ├── main.py             # FastAPI application entry point
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the backend server:
   ```bash
   python main.py
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:3000`

## Usage

### Sample Credentials

The system comes with pre-configured sample users:

**Administrator:**
- Username: `admin`
- Password: `admin123`
- Role: Administrator

**Regular Users:**
- Username: `user1`
- Password: `user123`
- Role: User

- Username: `john_doe`
- Password: `password123`
- Role: User

- Username: `jane_smith`
- Password: `password123`
- Role: User

### Features by Role

**Administrator:**
- Can view all employees in the system
- Access to admin dashboard
- Full system overview

**User:**
- Can only view their own profile
- Limited to personal information
- Cannot access other users' data

## API Endpoints

### Authentication
- `POST /auth/login` - Login with username, password, and role
- `GET /auth/me` - Get current user information

### Admin Routes (Admin only)
- `GET /admin/employees` - Get all employees

### User Routes
- `GET /user/profile` - Get user's own profile

## Technology Stack

### Frontend
- React 18
- TypeScript
- Vite
- Tailwind CSS
- Axios for API calls

### Backend
- FastAPI
- SQLAlchemy
- JWT Authentication
- Pydantic for data validation
- Python-dotenv for environment variables

## Security Features

- JWT token-based authentication
- Password hashing with bcrypt
- Role-based access control
- CORS configuration
- Input validation with Pydantic

## Development

### Adding New Users

You can add new users by modifying the `startup_event` function in `main.py` or by creating an API endpoint for user registration.

### Customizing Roles

To add more roles, modify the `role` field in the User model and update the authentication logic accordingly.

### Database

The application uses SQLite by default. To use a different database, update the `DATABASE_URL` in the `.env` file.

## Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
APP_NAME=Login System with RBAC
APP_VERSION=1.0.0
```

## License

This project is open source and available under the MIT License.
