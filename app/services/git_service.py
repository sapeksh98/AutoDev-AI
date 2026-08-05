from git import Repo


class GitService:

    @staticmethod
    def create_branch(repo_path: str, branch_name: str):

        repo = Repo(repo_path)

        repo.git.checkout("-b", branch_name)

    @staticmethod
    def status(repo_path: str):

        repo = Repo(repo_path)

        return repo.git.status()

    @staticmethod
    def diff(repo_path: str):

        repo = Repo(repo_path)

        return repo.git.diff()

    @staticmethod
    def add_all(repo_path: str):

        repo = Repo(repo_path)

        repo.git.add(A=True)

    @staticmethod
    def commit(repo_path: str, message: str):

        repo = Repo(repo_path)

        if repo.is_dirty(untracked_files=True):

            repo.index.commit(message)

    @staticmethod
    def push(repo_path: str):

        repo = Repo(repo_path)

        origin = repo.remote("origin")

        origin.push()