import json

from app.graph.state import GraphState
from app.config.llm import llm


def risk_agent(state: GraphState):

    prompt = f"""
You are a Principal Software Architect.

Requirement

{state["requirement"]}

Repository

{json.dumps(state["repository_index"], indent=2)}

Feasibility

{json.dumps(state["feasibility"], indent=2)}

Return ONLY JSON.

{{
    "risk":"LOW",
    "breaking_change":false,
    "estimated_effort":"LOW",
    "estimated_files":1,
    "rollback_required":false,
    "reason":""
}}
"""

    response = llm.invoke(prompt)

    text = response.content.strip()

    if text.startswith("```"):
        text = text.split("\n",1)[1]
        text = text.rsplit("```",1)[0]

    state["risk"] = json.loads(text)

    state["logs"].append(
        "Risk Analysis Completed"
    )

    return state