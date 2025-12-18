import pathlib

BASE_DIR = pathlib.Path(__file__).parent
OPEN_API_GEN_TEMPLATES_PATH = str(BASE_DIR / "project_gen" / "templates" / "python")
OPEN_API_GENERATOR_CLI_DOWNLOAD_PATH = str(BASE_DIR / "openapi-generator-cli-7.17.0.jar")
OPEN_API_GENERATOR_CLI_PATH = str(BASE_DIR / ".venv" / "bin" / "openapi-generator-cli-7.17.0.jar")
