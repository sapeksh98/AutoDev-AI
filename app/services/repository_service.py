from pathlib import Path

IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".idea",
    ".vscode"
}


class RepositoryService:

    @staticmethod
    def scan_repository(repo_path: str):

        repo = Path(repo_path)

        repository_map = {
            "files": [],
            "languages": {},
            "total_files": 0
        }

        for file in repo.rglob("*"):

            if any(part in IGNORE_DIRS for part in file.parts):
                continue

            if file.is_file():

                repository_map["files"].append(str(file.relative_to(repo)))

                suffix = file.suffix.lower()

                repository_map["languages"][suffix] = (
                    repository_map["languages"].get(suffix, 0) + 1
                )

        repository_map["total_files"] = len(repository_map["files"])

        return repository_map