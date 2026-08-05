from pathlib import Path


class ReadFileTool:

    @staticmethod
    def execute(file_path: str) -> str:

        file = Path(file_path)

        if not file.exists():
            raise FileNotFoundError(f"{file_path} not found")

        return file.read_text(
            encoding="utf-8",
            errors="ignore"
        )