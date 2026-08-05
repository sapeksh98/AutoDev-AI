import uuid
import shutil
from pathlib import Path

from git import Repo

WORKSPACE_ROOT = Path("workspace")


class WorkspaceService:

    @staticmethod
    def create_workspace():

        session_id = str(uuid.uuid4())

        workspace_path = WORKSPACE_ROOT / session_id

        workspace_path.mkdir(parents=True, exist_ok=True)

        return session_id, workspace_path

    @staticmethod
    def clone_repository(repo_url: str, workspace_path: Path):

        repo_path = workspace_path / "repository"

        Repo.clone_from(repo_url, repo_path)

        return str(repo_path)