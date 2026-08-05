from app.graph.state import GraphState


def dummy_agent(state: GraphState):
    print("Dummy Agent Executed")

    state["message"] = "Hello from Dummy Agent"

    return state