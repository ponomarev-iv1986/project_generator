# Source - https://stackoverflow.com/a
# Posted by Ben Jeffrey, modified by community. See post 'Timeline' for change history
# Retrieved 2025-12-15, License - CC BY-SA 4.0
import subprocess


def init_poetry():
    subprocess.run(["poetry", "install", "--no-root"])


def init_pre_commit():
    subprocess.run(["poetry", "add", "pre-commit"])
    subprocess.run(["poetry", "run", "pre-commit", "install"])
    subprocess.run(["poetry", "run", "pre-commit", "autoupdate"])


if __name__ == "__main__":
    init_poetry()
    init_pre_commit()
