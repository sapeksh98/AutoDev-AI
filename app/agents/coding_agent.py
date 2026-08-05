from pathlib import Path

from app.graph.state import GraphState

from app.config.llm import llm

from app.tools.read_file import ReadFileTool
from app.tools.apply_patch import ApplyPatchTool

from app.prompts.coding_prompt import build_prompt


def coding_agent(state: GraphState):

    repo = Path(state["local_repo_path"])

    modified = []

    state["logs"].append(
        f"Coding Attempt {state['retry_count'] + 1}"
    )

    valid_files = {
        f["file"]
        for f in state["repository_map"]["affected_files"]
    }

    for task in sorted(
        state["plan"]["tasks"],
        key=lambda x: x["priority"]
    ):

        if task["file"] not in valid_files:
            continue

        path = repo / task["file"]

        if not path.exists():
            continue

        code = ReadFileTool.execute(str(path))

        prompt = build_prompt(
            state["requirement"],
            task,
            code
        )

        response = llm.invoke(prompt)

        updated = response.content.strip()

        if updated.startswith("```"):
            updated = updated.split("\n", 1)[1]
            updated = updated.rsplit("```", 1)[0]

        ApplyPatchTool.execute(
            str(path),
            updated
        )

        modified.append(task["file"])

    state["modified_files"] = modified

    state["logs"].append("Coding Completed")

    return state