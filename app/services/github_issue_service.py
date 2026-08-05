import requests


class GitHubIssueService:

    @staticmethod
    def get_issue(issue_url: str):

        api = issue_url.replace(
            "https://github.com/",
            "https://api.github.com/repos/"
        )

        response = requests.get(api)

        response.raise_for_status()

        issue = response.json()

        return {
            "title": issue["title"],
            "description": issue["body"]
        }