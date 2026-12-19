import csv
import io
from typing import Any

from . import BaseReader


class CSVReader(BaseReader):
    def read(self, content: str) -> list[dict[str, Any]]:
        """Read CSV string content into a list of dictionaries."""
        reader = csv.DictReader(io.StringIO(content))
        return list(reader)
