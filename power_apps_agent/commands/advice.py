import click
from rich.console import Console
from rich.panel import Panel
from ..engine import PowerAppsAIEngine

console = Console()

@click.command()
@click.argument('scenario')
def advice(scenario):
    """Get best practice advice for a scenario."""
    engine = PowerAppsAIEngine()
    with console.status("[bold magenta]Getting advice..."):
        result = engine.get_advice(scenario)
    
    console.print(Panel(result, title="[bold magenta]Best Practices Advice", border_style="magenta"))
