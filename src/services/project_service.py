from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from src.repositories.project_repository import ProjectRepository
from src.models.project import Project


class ProjectService:
    def __init__(self, db: Session):
        self.repo = ProjectRepository(db)

    def create_project(self, name: str, description: str | None, owner_id: int) -> Project:
        return self.repo.create(name=name, description=description, owner_id=owner_id)

    def list_projects(self, owner_id: int) -> list[Project]:
        return self.repo.get_all_by_owner(owner_id)

    def get_project(self, project_id: int, user_id: int) -> Project:
        project = self.repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        if project.owner_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access forbidden")
        return project

    def update_project(self, project_id: int, user_id: int, name: str | None, description: str | None) -> Project:
        project = self.get_project(project_id, user_id)
        return self.repo.update(project, name=name, description=description)

    def delete_project(self, project_id: int, user_id: int) -> None:
        project = self.get_project(project_id, user_id)
        self.repo.delete(project)
