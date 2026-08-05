from pathlib import Path


def scan_repository(repo_path: str):

    repo = Path(repo_path)

    files = []
    languages = {}

    for file in repo.rglob("*"):

        if file.is_dir():
            continue

        if ".git" in str(file):
            continue

        ext = file.suffix.lower()

        languages[ext] = languages.get(ext, 0) + 1

        files.append(
            str(file.relative_to(repo))
        )

    return {
        "files": files,
        "languages": languages,
        "total_files": len(files)
    }