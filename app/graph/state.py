from typing import TypedDict, List, Dict, Any


class GraphState(TypedDict):

    session_id: str
    repository_url: str
    requirement: str
    jira_url: str
    github_issue_url: str
    markdown_file: str

    workspace: str
    local_repo_path: str

    repository_map: Dict[str, Any]
    repository_index: List[Dict[str, Any]]

    feasibility: Dict[str, Any]
    risk: Dict[str, Any]

    plan: Dict[str, Any]

    modified_files: List[str]

    git: Dict[str, Any]

    git_diff: str

    validation: Dict[str, Any]

    testing: Dict[str, Any]

    logs: List[str]

    retry_count: int