import subprocess
import sys
from pathlib import Path

from cookiecutter.main import cookiecutter

from project_gen.constants import COOKIECUTTER_TEMPLATES_PATH


def run_command(command: list[str]) -> str:
    print("Run command: ", " ".join(command))
    result = subprocess.run(args=command, text=True, capture_output=True)
    print("Result: ", result.stdout)
    if result.returncode != 0:
        print(f"Error: {result.stderr} for command: {' '.join(command)}")
        sys.exit(1)
    return result.stdout.strip()


def check_git_repository() -> None:
    command = ["git", "rev-parse", "--is-inside-work-tree"]
    is_work_tree = run_command(command)
    if is_work_tree != "true":
        print("Not in a GIT repository")
        sys.exit(1)


def get_git_user_info() -> tuple[str, str]:
    user_email = run_command(["git", "config", "--get", "user.email"])
    user_name = run_command(["git", "config", "--get", "user.name"])
    authors = f"{user_name or 'user'} <{user_email or 'user@example.com'}>"
    return user_email, authors


def get_git_repository_info() -> str:
    remote_url = run_command(["git", "config", "--get", "remote.origin.url"])
    remote = remote_url.split("/")[-1].split(".")[0]
    return remote


def create_project(template: str | None = None) -> None:
    if not template:
        template = str(COOKIECUTTER_TEMPLATES_PATH)
    print("Creating project")
    check_git_repository()
    user_email, authors = get_git_user_info()
    remote = get_git_repository_info()
    print(f"{authors} <{user_email}>")
    parent_dir = Path().cwd().parent
    extra_context = {
        "project_name": remote,
        "repository_name": remote,
        "user_email": user_email,
        "authors": authors,
    }
    cookiecutter(
        template=template,
        no_input=True,
        overwrite_if_exists=True,
        output_dir=parent_dir,
        extra_context=extra_context,
    )
    print("Project created")


def setup(template: str | None = None) -> None:
    create_project(template)


if __name__ == "__main__":
    create_project()
