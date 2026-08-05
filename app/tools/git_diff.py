from git import Repo


class GitDiffTool:

    @staticmethod
    def execute(repo_path: str):

        repo = Repo(repo_path)

        return repo.git.diff(
            "--ignore-space-at-eol"
        )