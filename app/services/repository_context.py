from pathlib import Path


class RepositoryContext:

    IGNORE = {
        ".git",
        "__pycache__",
        ".venv",
        "venv",
        "node_modules"
    }

    @staticmethod
    def build(repo_path: str):

        repo = Path(repo_path)

        context = []

        for file in repo.rglob("*"):

            if file.is_dir():
                continue

            if any(i in file.parts for i in RepositoryContext.IGNORE):
                continue

            try:
                content = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )
            except:
                continue

            context.append(
                {
                    "file": str(file.relative_to(repo)),
                    "exists": True,
                    "extension": file.suffix,
                    "lines": len(content.splitlines()),
                    "preview": content[:1000]
                }
            )

        return context