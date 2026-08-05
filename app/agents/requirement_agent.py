from app.graph.state import GraphState


def requirement_agent(state: GraphState):

    requirement = state["requirement"].strip()

    state["logs"].append("Requirement Received")

    state["requirement"] = requirement

    return state