from click.testing import CliRunner

from wizard.cli import cli
from wizard.readers.yaml_reader import YAMLReader
from wizard.writers.yaml_writer import YAMLWriter


def test_yaml_reader():
    reader = YAMLReader()
    content = "id: 1\nname: Alice"
    data = reader.read(content)
    assert data['name'] == 'Alice'
    assert data['id'] == 1

def test_yaml_writer():
    writer = YAMLWriter()
    data = {"id": 1, "name": "Alice"}
    result = writer.write(data)
    assert "name: Alice" in result
    assert "id: 1" in result

def test_yaml_cli_convert():
    runner = CliRunner()
    with runner.isolated_filesystem():
        with open("in.yaml", "w") as f:
            f.write("id: 1\nname: Alice")
        
        result = runner.invoke(cli, ["convert", "in.yaml", "out.csv"])
        assert result.exit_code == 0
        
        with open("out.csv", "r") as f:
            content = f.read()
            assert "name" in content
            assert "Alice" in content
