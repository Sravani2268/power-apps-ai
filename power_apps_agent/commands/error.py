import click
from rich.console import Console
from rich.panel import Panel
from ..engine import PowerAppsAIEngine

console = Console()

@click.command()
@click.argument('error_message')
def troubleshoot(error_message):
    """Troubleshoot Power Apps errors."""
    engine = PowerAppsAIEngine()
    with console.status("[bold red]Troubleshooting..."):
        result = engine.troubleshoot_error(error_message)
    
    console.print(Panel(result, title="[bold red]Troubleshooting Advice", border_style="red"))
