def build_prompt(
    requirement: str,
    task: dict,
    current_code: str
):

    return f"""
You are a Senior Software Engineer.

Requirement:

{requirement}

Task:

{task}

Current File:

{current_code}

Rules:

1. Modify ONLY this file.

2. Do NOT modify unrelated code.

3. Preserve formatting.

4. Preserve imports.

5. Preserve comments.

6. Return ONLY updated code.

No markdown.
"""