from app.graph.state import GraphState

from app.config.llm import llm
from app.tools.read_file import ReadFileTool
from app.tools.write_file import WriteFileTool


def coding_agent(state: GraphState):

    # Temporary: Hardcoded target file
    target_file = "README"

    full_path = f"{state['local_repo_path']}/{target_file}"

    code = ReadFileTool.execute(full_path)

    prompt = f"""
You are a senior software engineer.

Requirement:
{state['requirement']}

Current File:
{target_file}

Content:
{code}

Update the file based on the requirement.

Return ONLY the complete updated file.
"""

    response = llm.invoke(prompt)

    WriteFileTool.execute(
        full_path,
        response.content
    )

    state["modified_files"].append(target_file)

    state["logs"].append("Coding Completed")

    return state