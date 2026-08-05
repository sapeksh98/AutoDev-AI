import json

from app.graph.state import GraphState

from app.config.llm import llm

from app.services.repository_context import RepositoryContext


def impact_agent(state: GraphState):

    context = RepositoryContext.build(
        state["local_repo_path"]
    )

    state["repository_index"] = context

    prompt = f"""
You are a Principal Software Architect.

Requirement

{state["requirement"]}

Repository Context

{json.dumps(context, indent=2)}

Return ONLY JSON.

Schema

{{
    "affected_files":[
        {{
            "file":"",
            "reason":"",
            "exists":true,
            "risk":"LOW"
        }}
    ]
}}

Rules

1. NEVER invent filenames.

2. Only choose files where exists=true.

3. Every selected file must already exist.

4. Return JSON only.
"""

    response = llm.invoke(prompt)

    text = response.content.strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]

    state["repository_map"] = json.loads(text)

    state["logs"].append("Impact Analysis Completed")

    return state