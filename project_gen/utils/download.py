import os
import platform
import shutil

import requests

from constants import OPEN_API_GENERATOR_CLI_PATH, OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH


def download() -> None:
    url = (
        "https://repo1.maven.org/maven2/org/openapitools/"
        "openapi-generator-cli/7.17.0/openapi-generator-cli-7.17.0.jar"
    )
    with requests.get(url, stream=True, timeout=100, verify=False) as response:
        response.raise_for_status()
        with open(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, "wb") as f:
            for chunk in response.iter_content(chunk_size=1024):
                f.write(chunk)

        if platform.system() != "Windows":
            os.chmod(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, 0o755)

    shutil.move(OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH, OPEN_API_GENERATOR_CLI_PATH)


if __name__ == "__main__":
    download()
