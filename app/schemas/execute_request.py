from pydantic import BaseModel


class ExecuteRequest(BaseModel):
    repository_url: str
    requirement: str