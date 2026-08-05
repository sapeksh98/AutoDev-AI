from pydantic import BaseModel
from typing import List


class PlanTask(BaseModel):
    file: str
    action: str
    reason: str
    priority: int


class Plan(BaseModel):
    tasks: List[PlanTask]