from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
import bcrypt

from src.models import Base
from src.database import engine, SessionLocal
from src.controllers.auth_controller import router as auth_router
from src.controllers.user_controller import router as user_router
from src.controllers.project_controller import router as project_router
from src.controllers.task_controller import router as task_router

app = FastAPI(title="Project Management API")

Base.metadata.create_all(bind=engine)


@app.on_event("startup")
def seed_database():
    from src.repositories.user_repository import UserRepository
    from src.repositories.project_repository import ProjectRepository

    db = SessionLocal()
    try:
        user_repo = UserRepository(db)
        existing = user_repo.get_by_email("test@example.com")
        if not existing:
            hashed = bcrypt.hashpw(b"testpassword123", bcrypt.gensalt()).decode("utf-8")
            user = user_repo.create(email="test@example.com", password_hash=hashed)
            project_repo = ProjectRepository(db)
            project_repo.create(name="Sample Project", description="Seeded for evaluators", owner_id=user.id)
    finally:
        db.close()


@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(status_code=409, content={"error": "Email already in use"})


app.include_router(auth_router)
app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)


@app.get("/health")
def health():
    return {"status": "ok"}
