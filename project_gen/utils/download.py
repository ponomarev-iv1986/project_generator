import os
import platform
import shutil

import requests

from project_gen.constants import (
    OPEN_API_GENERATOR_CLI_PATH,
    OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH,
    OPEN_API_GENERATOR_DOWNLOAD_URL,
)


def download() -> None:
    with requests.get(OPEN_API_GENERATOR_DOWNLOAD_URL, stream=True, timeout=100, verify=False) as response:
        response.raise_for_status()
        with open(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, "wb") as f:
            for chunk in response.iter_content(chunk_size=1024):
                f.write(chunk)

        if platform.system() != "Windows":
            os.chmod(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, 0o755)

    shutil.move(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, OPEN_API_GENERATOR_CLI_PATH)


def init() -> None:
    if not OPEN_API_GENERATOR_CLI_PATH.exists():
        download()

    print("Downloaded OpenAPI Generator")
