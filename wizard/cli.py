import sys
from pathlib import Path
from xml.parsers.expat import ExpatError

import click
import toml
import yaml

from .converter import convert_content


def detect_format(filename: str) -> str | None:
    """Detect file format based on extension."""
    if filename == "-":
        return None
    ext = Path(filename).suffix.lower().lstrip('.')
    return ext if ext else None

@click.group()
def cli():
    """File Wizard - A tool to convert files between formats."""

@cli.command()
@click.argument('input_file', type=click.Path(allow_dash=True, exists=True, dir_okay=False))
@click.argument('output_file', type=click.Path(allow_dash=True, dir_okay=False))
@click.option('--in-format', help="Force input format (e.g. json, csv).")
@click.option('--out-format', help="Force output format (e.g. yaml, markdown).")
@click.option('--pretty', is_flag=True, help="Format output for readability.")
@click.option('--dry-run', is_flag=True, help="Preview without writing.")
@click.option('--verbose', is_flag=True, help="Step-by-step output.")
def convert(input_file: str, output_file: str, in_format: str, out_format: str, pretty: bool, dry_run: bool, verbose: bool):
    """Convert INPUT_FILE to OUTPUT_FILE. Use '-' for stdin/stdout."""
    
    in_fmt = in_format or detect_format(input_file)
    out_fmt = out_format or detect_format(output_file)
    
    if not in_fmt:
        click.echo("Error: Could not detect input format. Use --in-format.", err=True)
        sys.exit(1)
        
    if not out_fmt and output_file != "-":
        click.echo("Error: Could not detect output format. Use --out-format.", err=True)
        sys.exit(1)
        
    if not out_fmt and output_file == "-":
        click.echo("Error: Must provide --out-format when writing to stdout.", err=True)
        sys.exit(1)

    if input_file == "-":
        if verbose:
            click.echo("[*] Reading from standard input...", err=True)
        content = sys.stdin.read()
    else:
        if verbose:
            click.echo(f"[*] Reading file {input_file}...", err=True)
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()
            
    try:
        converted = convert_content(content, in_fmt, out_fmt, pretty=pretty, verbose=verbose)
    except (
        ValueError,
        TypeError,
        KeyError,
        OSError,
        UnicodeDecodeError,
        yaml.YAMLError,
        toml.TomlDecodeError,
        ExpatError,
    ) as e:
        click.echo(f"Conversion error: {e}", err=True)
        sys.exit(1)
        
    if dry_run:
        click.echo("\n--- DRY RUN PREVIEW ---", err=True)
        click.echo(converted)
        click.echo("-----------------------", err=True)
        if verbose:
            click.echo("[*] Dry run complete. No files written.", err=True)
        return

    if output_file == "-":
        sys.stdout.write(converted)
    else:
        if verbose:
            click.echo(f"[*] Writing to file {output_file}...", err=True)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(converted)
        if verbose:
            click.echo(f"[*] Conversion completed successfully: {output_file}", err=True)
