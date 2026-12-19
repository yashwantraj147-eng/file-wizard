from wizard.writers.markdown_writer import MarkdownWriter


def test_markdown_writer():
    writer = MarkdownWriter()
    data = [{"id": 1, "name": "Alice"}]
    result = writer.write(data)
    assert "| id | name |" in result
    assert "| 1 | Alice |" in result

def test_markdown_writer_empty():
    writer = MarkdownWriter()
    assert writer.write([]) == ""
    
def test_markdown_writer_dict():
    writer = MarkdownWriter()
    data = {"id": 1, "name": "Alice"}
    result = writer.write(data)
    assert "| id | name |" in result
