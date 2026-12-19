from typing import Any

from . import BaseWriter


class MarkdownWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        if isinstance(data, dict):
            data = [data]
            
        if not data:
            return ""

        headers = list(data[0].keys())
        header_row = "| " + " | ".join(headers) + " |"
        separator_row = "| " + " | ".join(["---"] * len(headers)) + " |"
        
        rows = [header_row, separator_row]
        for row in data:
            str_row = [str(row.get(h, "")) for h in headers]
            rows.append("| " + " | ".join(str_row) + " |")
            
        return "\n".join(rows) + "\n"
