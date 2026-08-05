from app.graph.state import GraphState

from app.services.testing_service import TestingService


def testing_agent(state: GraphState):

    report = TestingService.run_all(
        state["local_repo_path"]
    )

    state["testing"] = report

    state["logs"].append(
        "Testing Completed"
    )

    return state