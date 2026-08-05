from typing import TypedDict, List, Dict, Any


class GraphState(TypedDict):
    session_id: str

    repository_url: str

    requirement: str

    workspace: str

    repository_map: Dict[str, Any]

    plan: List[Dict[str, Any]]

    modified_files: List[str]

    git_diff: str

    validation: Dict[str, Any]

    testing: Dict[str, Any]

    logs: List[str]

    local_repo_path: str