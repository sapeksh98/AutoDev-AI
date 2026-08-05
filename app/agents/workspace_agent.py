from app.graph.state import GraphState
from app.services.workspace_service import WorkspaceService


def workspace_agent(state: GraphState):

    session_id, workspace = WorkspaceService.create_workspace()

    state["session_id"] = session_id
    state["workspace"] = str(workspace)

    if state["repository_url"]:

        local_repo = WorkspaceService.clone_repository(
            state["repository_url"],
            workspace
        )

        state["local_repo_path"] = local_repo

        state["logs"].append("Repository Cloned")

    else:

        state["logs"].append("Workspace Created")

    return state