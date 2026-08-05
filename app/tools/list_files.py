from pathlib import Path

IGNORE_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".idea",
    ".vscode"
}


class ListFilesTool:

    @staticmethod
    def execute(root_path: str):

        files = []

        root = Path(root_path)

        for file in root.rglob("*"):

            if any(part in IGNORE_DIRS for part in file.parts):
                continue

            if file.is_file():
                files.append(str(file.relative_to(root)))

        return files
    