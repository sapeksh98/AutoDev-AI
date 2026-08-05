import json

from app.graph.state import GraphState
from app.config.llm import llm


def feasibility_agent(state: GraphState):

    prompt = f"""
You are a Principal Software Architect.

Requirement

{state["requirement"]}

Repository Context

{json.dumps(state["repository_index"], indent=2)}

Determine if the repository contains enough code
to implement the requirement.

Return ONLY JSON.

{{
    "implementable": true,
    "confidence": 95,
    "reason": "",
    "missing_components": []
}}

Rules

1. Never hallucinate.

2. If backend does not exist,
implementable=false.

3. If required framework missing,
implementable=false.

4. Return JSON only.
"""

    response = llm.invoke(prompt)

    text = response.content.strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]

    state["feasibility"] = json.loads(text)

    state["logs"].append(
        "Feasibility Analysis Completed"
    )

    return state