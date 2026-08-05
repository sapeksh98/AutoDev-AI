from pathlib import Path


class RepositoryIndexer:

    @staticmethod
    def index(repo_path: str):

        repo = Path(repo_path)

        index = []

        for file in repo.rglob("*"):

            if file.is_dir():
                continue

            if ".git" in str(file):
                continue

            try:

                content = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

            except:

                continue

            index.append(
                {
                    "file": str(file.relative_to(repo)),
                    "content": content
                }
            )

        return index