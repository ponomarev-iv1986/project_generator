import click


from project_gen.utils.download import init
from project_gen.utils.generate_api_client import generate
from project_gen.utils.utils import setup


@click.group()
def cli() -> None: ...


@cli.command("setup")
@click.option("--template", "-t", required=False, default=None)
def setup_command(template: str | None) -> None:
    setup(template=template)
    init()


@cli.command("generate")
@click.option("--template", "-t", required=False, default=None)
def generate_command(template: str | None) -> None:
    generate(templates=template)


@cli.command("init")
def init_command() -> None:
    init()


cli.add_command(setup_command)
cli.add_command(generate_command)
cli.add_command(init_command)


if __name__ == "__main__":
    cli()
