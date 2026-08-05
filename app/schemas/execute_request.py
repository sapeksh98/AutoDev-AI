from pydantic import BaseModel


class ExecuteRequest(BaseModel):

    repository_url: str

    requirement: str | None = None

    jira_url: str | None = None

    github_issue_url: str | None = None

    markdown_file: str | None = None