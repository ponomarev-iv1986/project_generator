import click


from project_gen.utils.download import init
from project_gen.utils.generate_api_client import generate


@click.group()
def cli() -> None: ...


@cli.command("generate")
def generate_command() -> None:
    generate()


@cli.command("init")
def init_command() -> None:
    init()


cli.add_command(generate_command)
cli.add_command(init_command)


if __name__ == "__main__":
    cli()
