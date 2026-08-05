from langgraph.graph import StateGraph, START, END

from app.graph.state import GraphState
from app.agents.workspace_agent import workspace_agent
from app.agents.repository_agent import repository_agent
from app.agents.requirement_agent import requirement_agent

builder = StateGraph(GraphState)

builder.add_node("workspace_agent", workspace_agent)
builder.add_node("repository_agent", repository_agent)
builder.add_node("requirement_agent", requirement_agent)

builder.add_edge(START, "workspace_agent")
builder.add_edge("workspace_agent", "repository_agent")
builder.add_edge("repository_agent", "requirement_agent")
builder.add_edge("requirement_agent", END)

graph = builder.compile()