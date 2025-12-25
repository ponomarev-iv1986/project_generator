import pathlib

BASE_DIR = pathlib.Path(__file__).parent.parent
WORKING_DIR = pathlib.Path().cwd()

OPEN_API_GEN_TEMPLATES_PATH = BASE_DIR / "project_gen" / "templates" / "python"
OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH = WORKING_DIR / "openapi-generator-cli-7.17.0.jar"
OPEN_API_GENERATOR_CLI_PATH = WORKING_DIR / ".venv" / "bin" / "openapi-generator-cli-7.17.0.jar"

COOKIECUTTER_TEMPLATES_PATH = BASE_DIR / "project_gen" / "templates" / "project"

PACKAGE_PATH = WORKING_DIR / "clients" / "http"

OPEN_API_GENERATOR_DOWNLOAD_URL = (
    "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/7.17.0/openapi-generator-cli-7.17.0.jar"
)
