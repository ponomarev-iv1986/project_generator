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


if __name__ == "__main__":
    generate_api(
        path_to_jar="./openapi-generator-cli-7.17.0.jar",
        package_name="new_package",
        swagger_url="http://swagger_url/swagger.json",
        output_dir="./new_package",
        templates="/path_to_open_api_generator_templates",
    )
