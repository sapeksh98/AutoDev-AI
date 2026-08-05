from pydantic import BaseModel


class ValidationReport(BaseModel):
    passed: bool
    coverage: int
    feedback: str