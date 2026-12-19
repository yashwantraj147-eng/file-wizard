import csv
import io
from typing import Any

from . import BaseWriter


class CSVWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        if isinstance(data, dict):
            data = [data]
            
        if not data:
            return ""

        output = io.StringIO()
        fieldnames = list(data[0].keys())
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in data:
            flat_row = {k: (v if not isinstance(v, (dict, list)) else str(v)) for k, v in row.items()}
            writer.writerow(flat_row)
            
        return output.getvalue()
