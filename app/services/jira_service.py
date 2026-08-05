import os
import requests


class JiraService:

    @staticmethod
    def get_issue(issue_url: str):

        issue_key = issue_url.rstrip("/").split("/")[-1]

        api = f"{os.getenv('JIRA_BASE_URL')}/rest/api/3/issue/{issue_key}"

        response = requests.get(
            api,
            auth=(
                os.getenv("JIRA_EMAIL"),
                os.getenv("JIRA_API_TOKEN")
            ),
            headers={
                "Accept": "application/json"
            }
        )

        response.raise_for_status()

        data = response.json()

        fields = data["fields"]

        return {
            "title": fields["summary"],
            "description": fields["description"],
            "priority": fields["priority"]["name"]
            if fields.get("priority")
            else "Medium"
        }