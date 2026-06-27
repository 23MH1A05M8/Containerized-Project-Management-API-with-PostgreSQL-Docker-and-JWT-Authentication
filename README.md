# Project Management API

A production-ready RESTful API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy ORM**, **JWT Auth**, and **Docker**.

## Architecture

```
src/
├── models/        # ORM entity definitions (User, Project, Task)
├── repositories/  # Data access layer (no SQL in services!)
├── services/      # Business logic + authorization rules
├── controllers/   # HTTP route handlers + request validation
├── schemas/       # Pydantic DTOs (input/output validation)
├── config.py      # Environment settings
└── database.py    # Session management (Session-per-Request)
```

## Quick Start

### 1. Setup environment
```bash
cp .env.example .env
# Edit .env with your own JWT_SECRET
```

### 2. Run with Docker
```bash
docker-compose up --build
```
API available at: `http://localhost:8000`
Swagger docs at: `http://localhost:8000/docs`

### 3. Seeded Test Credentials
```
Email:    test@example.com
Password: testpassword123
```

## API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/auth/register` | No | Register new user |
| POST | `/api/auth/login` | No | Login, get JWT |
| GET | `/api/users/me` | JWT | Get own profile |
| POST | `/api/projects` | JWT | Create project |
| GET | `/api/projects` | JWT | List own projects |
| GET | `/api/projects/{id}` | JWT | Get project |
| PUT | `/api/projects/{id}` | JWT | Update project |
| DELETE | `/api/projects/{id}` | JWT | Delete project |
| POST | `/api/projects/{id}/tasks` | JWT | Create task |
| GET | `/api/projects/{id}/tasks` | JWT | List tasks |
| GET | `/api/tasks/{id}` | JWT | Get task |
| PUT | `/api/tasks/{id}` | JWT | Update task |
| DELETE | `/api/tasks/{id}` | JWT | Delete task |

## Running Tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```
