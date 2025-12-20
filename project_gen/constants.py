import pathlib

BASE_DIR = pathlib.Path(__file__).parent.parent
OPEN_API_GEN_TEMPLATES_PATH = BASE_DIR / "project_gen" / "templates" / "python"
OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH = BASE_DIR / "openapi-generator-cli-7.17.0.jar"
OPEN_API_GENERATOR_CLI_PATH = BASE_DIR / ".venv" / "bin" / "openapi-generator-cli-7.17.0.jar"
PACKAGE_PATH = BASE_DIR / "clients" / "http"

SWAGGER_URL = "http://185.185.143.231:5051/swagger/Account/swagger.json"
OPEN_API_GENERATOR_DOWNLOAD_URL = (
    "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/7.17.0/openapi-generator-cli-7.17.0.jar"
)
