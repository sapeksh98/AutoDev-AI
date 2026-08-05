from fastapi import APIRouter

from app.schemas.execute_request import ExecuteRequest
from app.core.state_factory import create_initial_state
from app.graph.workflow import graph

router = APIRouter()


@router.post("/execute")
def execute(request: ExecuteRequest):

    state = create_initial_state(

        repository_url=request.repository_url,

        requirement=request.requirement or "",

        jira_url=request.jira_url or "",

        github_issue_url=request.github_issue_url or "",

        markdown_file=request.markdown_file or ""
    )

    return graph.invoke(state)