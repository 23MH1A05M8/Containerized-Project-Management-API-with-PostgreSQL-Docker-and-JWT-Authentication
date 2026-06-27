from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.schemas.project_schema import ProjectCreateRequest, ProjectUpdateRequest, ProjectResponse
from src.services.project_service import ProjectService
from src.controllers.dependencies import get_current_user_id
from src.database import get_db

router = APIRouter(prefix="/api/projects", tags=["Projects"])


def get_project_service(db: Session = Depends(get_db)) -> ProjectService:
    return ProjectService(db)


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(
    body: ProjectCreateRequest,
    user_id: int = Depends(get_current_user_id),
    service: ProjectService = Depends(get_project_service),
):
    return service.create_project(name=body.name, description=body.description, owner_id=user_id)


@router.get("", response_model=list[ProjectResponse])
def list_projects(
    user_id: int = Depends(get_current_user_id),
    service: ProjectService = Depends(get_project_service),
):
    return service.list_projects(owner_id=user_id)


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: int,
    user_id: int = Depends(get_current_user_id),
    service: ProjectService = Depends(get_project_service),
):
    return service.get_project(project_id=project_id, user_id=user_id)


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(
    project_id: int,
    body: ProjectUpdateRequest,
    user_id: int = Depends(get_current_user_id),
    service: ProjectService = Depends(get_project_service),
):
    return service.update_project(project_id=project_id, user_id=user_id, name=body.name, description=body.description)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int,
    user_id: int = Depends(get_current_user_id),
    service: ProjectService = Depends(get_project_service),
):
    service.delete_project(project_id=project_id, user_id=user_id)
