from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.schemas.task_schema import TaskCreateRequest, TaskUpdateRequest, TaskResponse
from src.services.task_service import TaskService
from src.controllers.dependencies import get_current_user_id
from src.database import get_db

router = APIRouter(tags=["Tasks"])


def get_task_service(db: Session = Depends(get_db)) -> TaskService:
    return TaskService(db)


# Nested: create + list tasks under a project
@router.post("/api/projects/{project_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    project_id: int,
    body: TaskCreateRequest,
    user_id: int = Depends(get_current_user_id),
    service: TaskService = Depends(get_task_service),
):
    return service.create_task(project_id=project_id, user_id=user_id, title=body.title, description=body.description, task_status=body.status)


@router.get("/api/projects/{project_id}/tasks", response_model=list[TaskResponse])
def list_tasks(
    project_id: int,
    user_id: int = Depends(get_current_user_id),
    service: TaskService = Depends(get_task_service),
):
    return service.list_tasks(project_id=project_id, user_id=user_id)


# Standalone task routes
@router.get("/api/tasks/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    user_id: int = Depends(get_current_user_id),
    service: TaskService = Depends(get_task_service),
):
    return service.get_task(task_id=task_id, user_id=user_id)


@router.put("/api/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    body: TaskUpdateRequest,
    user_id: int = Depends(get_current_user_id),
    service: TaskService = Depends(get_task_service),
):
    return service.update_task(task_id=task_id, user_id=user_id, title=body.title, description=body.description, task_status=body.status)


@router.delete("/api/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    user_id: int = Depends(get_current_user_id),
    service: TaskService = Depends(get_task_service),
):
    service.delete_task(task_id=task_id, user_id=user_id)
