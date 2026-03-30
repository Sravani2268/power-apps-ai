import click
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from ..engine import PowerAppsAIEngine

console = Console()

@click.group()
def formula():
    """Commands for Power Fx formulas."""
    pass

@formula.command()
@click.argument('task')
def generate(task):
    """Generate a Power Fx formula from natural language."""
    engine = PowerAppsAIEngine()
    with console.status("[bold green]Generating formula..."):
        result = engine.generate_formula(task)
    
    console.print(Panel(result, title="[bold blue]Power Fx Formula", border_style="blue"))

@formula.command()
@click.argument('formula_text')
def explain(formula_text):
    """Explain a Power Fx formula."""
    engine = PowerAppsAIEngine()
    with console.status("[bold green]Analyzing formula..."):
        result = engine.explain_formula(formula_text)
    
    console.print(Panel(result, title="[bold yellow]Formula Explanation", border_style="yellow"))
