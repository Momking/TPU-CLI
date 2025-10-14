import typer
from tpu import specs, isa, simulator

app = typer.Typer(help="CLI tool for interacting with Nishant's TPU")

@app.command()
def info():
    """Show TPU specifications"""
    typer.echo("=== TPU Specifications ===")
    for key, value in specs.get_specs().items():
        typer.echo(f"{key:15}: {value}")

@app.command()
def show_isa():
    """Show supported TPU instructions"""
    typer.echo("=== Supported Instructions ===")
    for inst in isa.get_instructions():
        typer.echo(f"- {inst['name']:6} : {inst['desc']}")

@app.command()
def run(program: str):
    """Run a binary or test file on the TPU simulator"""
    typer.echo(f"Running program: {program}")
    simulator.run(program)

if __name__ == "__main__":
    app()

