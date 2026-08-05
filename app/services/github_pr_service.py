from github import Github


class GitHubPRService:

    @staticmethod
    def create_pull_request(
        token,
        repo_name,
        title,
        body,
        head,
        base="main"
    ):

        g = Github(token)

        repo = g.get_repo(repo_name)

        pr = repo.create_pull(
            title=title,
            body=body,
            head=head,
            base=base
        )

        return pr.html_url