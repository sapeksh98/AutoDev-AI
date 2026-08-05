from pathlib import Path


class ApplyPatchTool:

    @staticmethod
    def execute(file_path: str, updated_content: str):

        Path(file_path).write_text(
            updated_content,
            encoding="utf-8"
        )