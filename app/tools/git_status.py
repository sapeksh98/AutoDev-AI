from git import Repo


class GitStatusTool:

    @staticmethod
    def execute(repo_path: str):

        repo = Repo(repo_path)

        return repo.git.status()