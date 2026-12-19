from .readers.csv_reader import CSVReader
from .readers.json_reader import JSONReader
from .readers.toml_reader import TOMLReader
from .readers.xml_reader import XMLReader
from .readers.yaml_reader import YAMLReader
from .writers.csv_writer import CSVWriter
from .writers.json_writer import JSONWriter
from .writers.markdown_writer import MarkdownWriter
from .writers.toml_writer import TOMLWriter
from .writers.xml_writer import XMLWriter
from .writers.yaml_writer import YAMLWriter

READERS = {
    'csv': CSVReader,
    'json': JSONReader,
    'yaml': YAMLReader,
    'yml': YAMLReader,
    'xml': XMLReader,
    'toml': TOMLReader,
}

WRITERS = {
    'csv': CSVWriter,
    'json': JSONWriter,
    'yaml': YAMLWriter,
    'yml': YAMLWriter,
    'xml': XMLWriter,
    'toml': TOMLWriter,
    'markdown': MarkdownWriter,
    'md': MarkdownWriter,
}

def convert_content(content: str, in_fmt: str, out_fmt: str, pretty: bool = False, verbose: bool = False) -> str:
    """
    Convert content from in_fmt to out_fmt using registered readers and writers.
    """
    in_fmt = in_fmt.lower().lstrip('.')
    out_fmt = out_fmt.lower().lstrip('.')
    
    if in_fmt not in READERS:
        raise ValueError(f"Input format '{in_fmt}' is not supported. Supported: {', '.join(READERS.keys())}")
        
    if out_fmt not in WRITERS:
        raise ValueError(f"Output format '{out_fmt}' is not supported. Supported: {', '.join(WRITERS.keys())}")
        
    reader = READERS[in_fmt]()
    writer = WRITERS[out_fmt]()
    
    if verbose:
        import click
        click.echo(f"[*] Reading {in_fmt.upper()} content...", err=True)
        
    data = reader.read(content)
    
    if verbose:
        import click
        click.echo("[*] Parse complete.", err=True)
        click.echo(f"[*] Writing to {out_fmt.upper()} format (pretty={pretty})...", err=True)
        
    result = writer.write(data, pretty=pretty)
    return result
