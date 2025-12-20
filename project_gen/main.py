from constants import OPEN_API_GENERATOR_CLI_PATH, BASE_DIR, OPEN_API_GEN_TEMPLATES_PATH, SWAGGER_URL, PACKAGE_PATH
from project_gen.utils.download import download
from project_gen.utils.generate_api_client import generate_api, move_files, replace_imports_in_files

if __name__ == "__main__":
    package_name = "new_package"
    download()
    generate_api(
        path_to_jar=str(OPEN_API_GENERATOR_CLI_PATH),
        package_name=package_name,
        swagger_url=SWAGGER_URL,
        output_dir=str(BASE_DIR / package_name),
        templates=str(OPEN_API_GEN_TEMPLATES_PATH),
    )
    move_files(package_name)
    replace_imports_in_files(PACKAGE_PATH, package_name)
