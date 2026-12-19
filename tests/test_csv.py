from click.testing import CliRunner

from wizard.cli import cli
from wizard.readers.csv_reader import CSVReader
from wizard.writers.csv_writer import CSVWriter


def test_csv_reader():
    reader = CSVReader()
    content = "id,name\n1,Alice\n2,Bob"
    data = reader.read(content)
    assert len(data) == 2
    assert data[0]['name'] == 'Alice'
    assert data[1]['id'] == '2'

def test_csv_writer():
    writer = CSVWriter()
    data = [{"id": "1", "name": "Alice"}]
    result = writer.write(data)
    assert "id,name" in result
    assert "1,Alice" in result

def test_csv_cli_convert():
    runner = CliRunner()
    with runner.isolated_filesystem():
        with open("in.csv", "w") as f:
            f.write("id,name\n1,Alice\n")
        
        result = runner.invoke(cli, ["convert", "in.csv", "out.json"])
        assert result.exit_code == 0
        
        with open("out.json", "r") as f:
            content = f.read()
            assert "Alice" in content
            assert "1" in content
