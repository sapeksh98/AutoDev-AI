from app.graph.state import GraphState


def create_initial_state(
    repository_url: str,
    requirement: str = "",
    jira_url: str = "",
    github_issue_url: str = "",
    markdown_file: str = ""
) -> GraphState:

    return {

        "session_id": "",

        "repository_url": repository_url,

        "requirement": requirement,

        "jira_url": jira_url,

        "github_issue_url": github_issue_url,

        "markdown_file": markdown_file,

        "workspace": "",

        "local_repo_path": "",

        "repository_map": {},

        "repository_index": [],

        "feasibility": {},

        "risk": {},

        "plan": {},

        "modified_files": [],

        "git_diff": "",

        "validation": {},

        "testing": {},

        "logs": [],

        "retry_count": 0
    }