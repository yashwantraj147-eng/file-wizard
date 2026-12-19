from click.testing import CliRunner

from wizard.cli import cli
from wizard.readers.json_reader import JSONReader
from wizard.writers.json_writer import JSONWriter


def test_json_reader():
    reader = JSONReader()
    content = '{"id": 1, "name": "Alice"}'
    data = reader.read(content)
    assert data['name'] == 'Alice'
    assert data['id'] == 1

def test_json_writer():
    writer = JSONWriter()
    data = {"id": 1, "name": "Alice"}
    result = writer.write(data)
    assert '"name": "Alice"' in result
    assert '"id": 1' in result

def test_json_cli_convert():
    runner = CliRunner()
    with runner.isolated_filesystem():
        with open("in.json", "w") as f:
            f.write('{"id": 1, "name": "Alice"}')
        
        result = runner.invoke(cli, ["convert", "in.json", "out.yaml"])
        assert result.exit_code == 0
        
        with open("out.yaml", "r") as f:
            content = f.read()
            assert "Alice" in content
            assert "id: 1" in content
