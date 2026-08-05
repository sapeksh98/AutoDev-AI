from fastapi import APIRouter

from app.schemas.execute_request import ExecuteRequest
from app.graph.workflow import graph

router = APIRouter()


@router.post("/execute")
def execute(request: ExecuteRequest):

    state = {
        "session_id": "",
        "repository_url": request.repository_url,
        "requirement": request.requirement,
        "workspace": "",
        "local_repo_path": "",
        "repository_map": {},
        "plan": [],
        "modified_files": [],
        "git_diff": "",
        "validation": {},
        "testing": {},
        "logs": []
    }

    result = graph.invoke(state)

    return result