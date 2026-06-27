from pydantic import BaseModel
from datetime import datetime
from src.models.task import TaskStatus


class TaskCreateRequest(BaseModel):
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO


class TaskUpdateRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: TaskStatus
    project_id: int
    created_at: datetime

    model_config = {"from_attributes": True}
