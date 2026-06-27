from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from src.repositories.task_repository import TaskRepository
from src.repositories.project_repository import ProjectRepository
from src.models.task import Task, TaskStatus


class TaskService:
    def __init__(self, db: Session):
        self.task_repo = TaskRepository(db)
        self.project_repo = ProjectRepository(db)

    def _verify_project_ownership(self, project_id: int, user_id: int):
        project = self.project_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        if project.owner_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access forbidden")
        return project

    def create_task(self, project_id: int, user_id: int, title: str, description: str | None, task_status: TaskStatus) -> Task:
        self._verify_project_ownership(project_id, user_id)
        return self.task_repo.create(title=title, description=description, status=task_status, project_id=project_id)

    def list_tasks(self, project_id: int, user_id: int) -> list[Task]:
        self._verify_project_ownership(project_id, user_id)
        return self.task_repo.get_by_project(project_id)

    def get_task(self, task_id: int, user_id: int) -> Task:
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        self._verify_project_ownership(task.project_id, user_id)
        return task

    def update_task(self, task_id: int, user_id: int, title: str | None, description: str | None, task_status: TaskStatus | None) -> Task:
        task = self.get_task(task_id, user_id)
        return self.task_repo.update(task, title=title, description=description, status=task_status)

    def delete_task(self, task_id: int, user_id: int) -> None:
        task = self.get_task(task_id, user_id)
        self.task_repo.delete(task)
