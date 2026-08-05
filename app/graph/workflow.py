from langgraph.graph import StateGraph, START, END

from app.graph.state import GraphState

from app.agents.workspace_agent import workspace_agent
from app.agents.requirement_agent import requirement_agent
from app.agents.impact_agent import impact_agent
from app.agents.feasibility_agent import feasibility_agent
from app.agents.risk_agent import risk_agent
from app.agents.planning_agent import planning_agent
from app.agents.coding_agent import coding_agent
from app.agents.validation_agent import validation_agent
from app.agents.testing_agent import testing_agent
from app.agents.git_agent import git_agent
from app.agents.github_pr_agent import github_pr_agent

builder = StateGraph(GraphState)

builder.add_node("workspace_agent", workspace_agent)
builder.add_node("requirement_agent", requirement_agent)
builder.add_node("impact_agent", impact_agent)
builder.add_node("feasibility_agent", feasibility_agent)
builder.add_node("risk_agent", risk_agent)
builder.add_node("planning_agent", planning_agent)
builder.add_node("coding_agent", coding_agent)
builder.add_node("validation_agent", validation_agent)
builder.add_node("testing_agent", testing_agent)
builder.add_node("git_agent", git_agent)
builder.add_node("github_pr_agent", github_pr_agent)

builder.add_edge(START, "workspace_agent")
builder.add_edge("workspace_agent", "requirement_agent")
builder.add_edge("requirement_agent", "impact_agent")
builder.add_edge("impact_agent", "feasibility_agent")


def feasibility_router(state: GraphState):

    if state["feasibility"]["implementable"]:
        return "risk_agent"

    return END


builder.add_conditional_edges(
    "feasibility_agent",
    feasibility_router
)

builder.add_edge("risk_agent", "planning_agent")
builder.add_edge("planning_agent", "coding_agent")
builder.add_edge("coding_agent", "validation_agent")


def validation_router(state: GraphState):

    if state["validation"]["passed"]:
        return "testing_agent"

    if state["retry_count"] >= 3:
        return END

    return "coding_agent"


builder.add_conditional_edges(
    "validation_agent",
    validation_router
)


def testing_router(state: GraphState):

    lint_ok = state["testing"]["lint"]["success"]
    tests_ok = state["testing"]["tests"]["success"]

    if lint_ok and tests_ok:
        return "git_agent"

    if state["retry_count"] >= 3:
        return END

    state["retry_count"] += 1

    return "coding_agent"


builder.add_conditional_edges(
    "testing_agent",
    testing_router
)

builder.add_edge(
    "git_agent",
    "github_pr_agent"
)

builder.add_edge(
    "github_pr_agent",
    END
)

graph = builder.compile()