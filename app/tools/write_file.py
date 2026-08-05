from pathlib import Path


class WriteFileTool:

    @staticmethod
    def execute(file_path: str, content: str):

        file = Path(file_path)

        file.write_text(
            content,
            encoding="utf-8"
        )