from click.testing import CliRunner

from wizard.cli import cli
from wizard.readers.toml_reader import TOMLReader
from wizard.writers.toml_writer import TOMLWriter


def test_toml_reader():
    reader = TOMLReader()
    content = "id = 1\nname = 'Alice'"
    data = reader.read(content)
    assert data['name'] == 'Alice'
    assert data['id'] == 1

def test_toml_writer():
    writer = TOMLWriter()
    data = {"id": 1, "name": "Alice"}
    result = writer.write(data)
    assert 'name = "Alice"' in result

def test_toml_cli_convert():
    runner = CliRunner()
    with runner.isolated_filesystem():
        with open("in.toml", "w") as f:
            f.write("id = 1\nname = 'Alice'")
        
        result = runner.invoke(cli, ["convert", "in.toml", "out.json"])
        assert result.exit_code == 0
        
        with open("out.json", "r") as f:
            content = f.read()
            assert "Alice" in content
