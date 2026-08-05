import json

from app.graph.state import GraphState

from app.config.llm import llm


def planning_agent(state: GraphState):

    prompt = f"""
You are a Principal Engineer.

Requirement

{state["requirement"]}

Affected Files

{json.dumps(state["repository_map"], indent=2)}

Repository Context

{json.dumps(state["repository_index"], indent=2)}

Return ONLY JSON.

Schema

{{
    "tasks":[
        {{
            "file":"",
            "action":"",
            "reason":"",
            "priority":1
        }}
    ]
}}

Rules

1. NEVER create new files.

2. Only use files present in affected_files.

3. Sort by priority.

4. Return JSON only.
"""

    response = llm.invoke(prompt)

    text = response.content.strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]

    state["plan"] = json.loads(text)

    state["logs"].append("Planning Completed")

    return state