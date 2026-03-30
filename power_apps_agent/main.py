import click
from .commands.formula import formula
from .commands.error import troubleshoot
from .commands.advice import advice

@click.group()
def cli():
    """AI Agent for Power Apps Day-to-Day Tasks."""
    pass

cli.add_command(formula)
cli.add_command(troubleshoot)
cli.add_command(advice)

if __name__ == '__main__':
    cli()
