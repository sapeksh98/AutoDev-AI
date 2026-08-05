import subprocess


class TestingService:

    @staticmethod
    def run_command(command: list[str], cwd: str):

        try:

            result = subprocess.run(
                command,
                cwd=cwd,
                capture_output=True,
                text=True
            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }

        except Exception as e:

            return {
                "success": False,
                "stdout": "",
                "stderr": str(e),
                "returncode": -1
            }

    @staticmethod
    def run_all(repo_path: str):

        return {

            "lint": TestingService.run_command(
                ["ruff", "check", "."],
                repo_path
            ),

            "tests": TestingService.run_command(
                ["pytest"],
                repo_path
            )

        }