from click.testing import CliRunner

from wizard.cli import cli
from wizard.readers.xml_reader import XMLReader
from wizard.writers.xml_writer import XMLWriter


def test_xml_reader():
    reader = XMLReader()
    content = "<root><id>1</id><name>Alice</name></root>"
    data = reader.read(content)
    assert data['root']['name'] == 'Alice'
    assert data['root']['id'] == '1'

def test_xml_writer():
    writer = XMLWriter()
    data = {"root": {"id": "1", "name": "Alice"}}
    result = writer.write(data)
    assert "<name>Alice</name>" in result

def test_xml_cli_convert():
    runner = CliRunner()
    with runner.isolated_filesystem():
        with open("in.xml", "w") as f:
            f.write("<root><id>1</id><name>Alice</name></root>")
        
        result = runner.invoke(cli, ["convert", "in.xml", "out.json"])
        assert result.exit_code == 0
        
        with open("out.json", "r") as f:
            content = f.read()
            assert "Alice" in content
