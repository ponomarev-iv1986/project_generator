import shutil
from pathlib import Path

import toml

from project_gen.constants import PACKAGE_PATH, OPEN_API_GENERATOR_CLI_PATH, WORKING_DIR, OPEN_API_GEN_TEMPLATES_PATH
from project_gen.utils.utils import run_command


def generate_api(
    path_to_jar: str,
    package_name: str,
    swagger_url: str,
    output_dir: str,
    templates: str | None = None,
) -> None:
    command = [
        "java",
        "-jar",
        path_to_jar,
        "generate",
        "-i",
        swagger_url,
        "-g",
        "python",
        "-o",
        output_dir,
        "--library",
        "asyncio",
        "--package-name",
        package_name,
        "--skip-validate-spec",
    ]
    if templates:
        command.extend(["-t", templates])
    run_command(command)


def move_files(package_name: str) -> None:
    if (PACKAGE_PATH / package_name).is_dir():
        shutil.rmtree(PACKAGE_PATH / package_name)
    shutil.move(WORKING_DIR / package_name / package_name, PACKAGE_PATH / package_name)
    shutil.rmtree(package_name)


def replace_imports_in_files(directory: Path, package_name: str) -> None:
    from_search_pattern = f"from {package_name}"
    import_search_pattern = f"import {package_name}"
    replace_pattern = f"clients.http.{package_name}"

    for file_path in directory.rglob("*.py"):
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        updated_lines = []
        for line in lines:
            line = line.replace(from_search_pattern, f"from {replace_pattern}")
            line = line.replace(import_search_pattern, f"import {replace_pattern}")
            line = line.replace(
                f"klass = getattr({package_name}.models, klass)",
                f"klass = getattr(clients.http.{package_name}.models, klass)",
            )
            updated_lines.append(line)

        with open(file_path, "w", encoding="utf-8") as file:
            file.writelines(updated_lines)


def generate(templates: str | None = None) -> None:
    with open("testproject.toml") as config_file:
        config = toml.load(config_file)

    if not templates:
        templates = str(OPEN_API_GEN_TEMPLATES_PATH)

    for http_service in config["http"]:
        package_name = http_service["service_name"].replace("-", "_")
        swagger_url = http_service["swagger"]
        generate_api(
            path_to_jar=str(OPEN_API_GENERATOR_CLI_PATH),
            package_name=package_name,
            swagger_url=swagger_url,
            output_dir=str(WORKING_DIR / package_name),
            templates=templates,
        )
        move_files(package_name)
        replace_imports_in_files(PACKAGE_PATH, package_name)
