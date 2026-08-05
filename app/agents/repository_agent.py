from app.graph.state import GraphState

from app.services.repository_service import scan_repository
from app.services.repository_indexer import RepositoryIndexer


def repository_agent(state: GraphState):

    repo_map = scan_repository(
        state["local_repo_path"]
    )

    state["repository_map"] = repo_map

    state["repository_index"] = RepositoryIndexer.index(
        state["local_repo_path"]
    )

    state["logs"].append("Repository Scanned")

    return state