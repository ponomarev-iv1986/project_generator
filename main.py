from constants import OPEN_API_GENERATOR_CLI_PATH, BASE_DIR, OPEN_API_GEN_TEMPLATES_PATH
from project_gen.utils.download import download
from project_gen.utils.generate_api_client import generate_api

if __name__ == "__main__":
    download()
    generate_api(
        path_to_jar=OPEN_API_GENERATOR_CLI_PATH,
        package_name="new_package",
        swagger_url="http://5.63.153.31:5051/swagger/Account/swagger.json",
        output_dir=str(BASE_DIR / "new_package"),
        templates=OPEN_API_GEN_TEMPLATES_PATH,
    )
