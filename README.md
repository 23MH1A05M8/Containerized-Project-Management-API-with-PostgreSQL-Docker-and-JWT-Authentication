# 🚀 Project Management API

A production-ready **Project Management REST API** built with **FastAPI**, **PostgreSQL**, **SQLAlchemy ORM**, **JWT Authentication**, and **Docker**.

The API enables users to securely manage projects and tasks with role-based ownership, authentication, and complete CRUD functionality.

---

# 📌 Features

* 🔐 JWT Authentication
* 👤 User Registration & Login
* 📁 Project Management (CRUD)
* ✅ Task Management (CRUD)
* 🔒 Protected Routes
* 🗄 PostgreSQL Database
* 🏗 Layered Architecture
* 🐳 Docker Support
* 📖 Interactive Swagger Documentation
* 🧪 Automated API Testing using Pytest

---

# 🛠 Tech Stack

| Technology | Purpose           |
| ---------- | ----------------- |
| FastAPI    | Backend Framework |
| PostgreSQL | Database          |
| SQLAlchemy | ORM               |
| JWT        | Authentication    |
| Pydantic   | Data Validation   |
| Docker     | Containerization  |
| Pytest     | API Testing       |
| Uvicorn    | ASGI Server       |

---

# 📂 Project Structure

```
project_api/

├── src/
│   ├── controllers/
│   ├── services/
│   ├── repositories/
│   ├── models/
│   ├── schemas/
│   ├── database.py
│   └── config.py
│
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── main.py
└── .env.example
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/23MH1A05M8/Containerized-Project-Management-API-with-PostgreSQL-Docker-and-JWT-Authentication.git
cd Containerized-Project-Management-API-with-PostgreSQL-Docker-and-JWT-Authentication
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file.

Example:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=projectdb

DATABASE_URL=postgresql://postgres:postgres@db:5432/projectdb

JWT_SECRET=your_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# 🐳 Run Using Docker

```bash
docker-compose up --build
```

---

# ▶ Run Locally

```bash
uvicorn main:app --reload
```

Server:

```
http://localhost:8000
```

---

# 📖 API Documentation

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# 🔑 Seeded Test Account

```
Email:
test@example.com

Password:
testpassword123
```

---

# 📌 API Endpoints

## Authentication

| Method | Endpoint           |
| ------ | ------------------ |
| POST   | /api/auth/register |
| POST   | /api/auth/login    |

---

## User

| Method | Endpoint      |
| ------ | ------------- |
| GET    | /api/users/me |

---

## Projects

| Method | Endpoint           |
| ------ | ------------------ |
| POST   | /api/projects      |
| GET    | /api/projects      |
| GET    | /api/projects/{id} |
| PUT    | /api/projects/{id} |
| DELETE | /api/projects/{id} |

---

## Tasks

| Method | Endpoint                 |
| ------ | ------------------------ |
| POST   | /api/projects/{id}/tasks |
| GET    | /api/projects/{id}/tasks |
| GET    | /api/tasks/{id}          |
| PUT    | /api/tasks/{id}          |
| DELETE | /api/tasks/{id}          |

---

# 🧪 Run Tests

```bash
pytest tests -v
```

---

# 🏗 Architecture

```
Client
   │
   ▼
Controllers
   │
   ▼
Services
   │
   ▼
Repositories
   │
   ▼
PostgreSQL Database
```


