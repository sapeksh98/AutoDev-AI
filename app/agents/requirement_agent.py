from app.graph.state import GraphState

from app.services.jira_service import JiraService
from app.services.github_issue_service import GitHubIssueService
from app.services.markdown_service import MarkdownService


def requirement_agent(state: GraphState):

    if state["requirement"]:

        state["logs"].append("Plain Requirement Loaded")

        return state

    if state["jira_url"]:

        issue = JiraService.get_issue(
            state["jira_url"]
        )

        state["requirement"] = f"""
Title:
{issue["title"]}

Description:
{issue["description"]}

Priority:
{issue["priority"]}
"""

        state["logs"].append("Jira Loaded")

        return state

    if state["github_issue_url"]:

        issue = GitHubIssueService.get_issue(
            state["github_issue_url"]
        )

        state["requirement"] = f"""
Title:
{issue["title"]}

Description:
{issue["description"]}
"""

        state["logs"].append("GitHub Issue Loaded")

        return state

    if state["markdown_file"]:

        state["requirement"] = MarkdownService.load(
            state["markdown_file"]
        )

        state["logs"].append("Markdown Loaded")

        return state

    return state