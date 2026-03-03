"""Command-line interface for MRVO Framework."""

import click
from pathlib import Path
from mrvo import OntologyManager, QueryEngine

@click.group()
def cli():
    """MRVO Framework Command Line Interface."""
    pass

@cli.command()
@click.argument('file')
def load(file):
    """Load ontology or data file."""
    manager = OntologyManager()
    manager.load_ontology(file)
    click.echo(f"Loaded {file}")

@cli.command()
@click.option('--rules', '-r', help='SWRL rules file')
def reason(rules):
    """Run reasoning with SWRL rules."""
    click.echo(f"Running reasoning with rules: {rules}")

@cli.command()
@click.argument('query_file')
@click.option('--format', '-f', default='table')
def query(query_file, format):
    """Execute SPARQL query from file."""
    click.echo(f"Executing query from {query_file}")

@cli.command()
@click.option('--port', '-p', default=8080)
def serve(port):
    """Start web dashboard."""
    click.echo(f"Starting web server on port {port}")

if __name__ == '__main__':
    cli()