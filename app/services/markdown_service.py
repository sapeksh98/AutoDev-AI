from pathlib import Path


class MarkdownService:

    @staticmethod
    def load(path: str):

        return Path(path).read_text(
            encoding="utf-8"
        )