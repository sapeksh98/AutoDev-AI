from app.graph.state import GraphState
from app.services.repository_service import RepositoryService


def repository_agent(state: GraphState):

    repo_map = RepositoryService.scan_repository(
        state["local_repo_path"]
    )

    state["repository_map"] = repo_map

    state["logs"].append("Repository Scanned")

    return state