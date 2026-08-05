import uuid

from app.graph.state import GraphState

from app.services.git_service import GitService


def git_agent(state: GraphState):

    branch = f"ai/{uuid.uuid4().hex[:8]}"

    GitService.create_branch(
        state["local_repo_path"],
        branch
    )

    GitService.add_all(
        state["local_repo_path"]
    )

    GitService.commit(
        state["local_repo_path"],
        state["requirement"]
    )

    state["git"] = {

        "branch": branch,

        "status": GitService.status(
            state["local_repo_path"]
        ),

        "diff": GitService.diff(
            state["local_repo_path"]
        )

    }

    state["logs"].append(
        "Git Commit Completed"
    )

    return state