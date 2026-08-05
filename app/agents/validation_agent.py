import json

from app.graph.state import GraphState
from app.config.llm import llm

from app.tools.git_diff import GitDiffTool
from app.tools.git_status import GitStatusTool


def validation_agent(state: GraphState):

    diff = GitDiffTool.execute(
        state["local_repo_path"]
    )

    status = GitStatusTool.execute(
        state["local_repo_path"]
    )

    state["git_diff"] = diff

    prompt = f"""
You are a Senior Software Reviewer.

Requirement:
{state["requirement"]}

Implementation Plan:
{json.dumps(state["plan"], indent=2)}

Modified Files:
{state["modified_files"]}

Git Status:
{status}

Git Diff:
{diff}

Review the implementation.

Check:
1. Were all requested changes implemented?
2. Were unrelated files modified?
3. Does the implementation satisfy the requirement?
4. Is anything missing?

Return ONLY valid JSON.

{{
    "passed": true,
    "coverage": 100,
    "feedback": "Short review"
}}

Do NOT return markdown.
"""

    response = llm.invoke(prompt)

    text = response.content.strip()

    # Remove markdown if present
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]

    try:
        state["validation"] = json.loads(text)
    except Exception:
        state["validation"] = {
            "passed": False,
            "coverage": 0,
            "feedback": "Failed to parse LLM response."
        }

    if not state["validation"]["passed"]:
        state["retry_count"] += 1

    state["logs"].append("Validation Completed")

    return state