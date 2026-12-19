import json
from typing import Any

from . import BaseReader


class JSONReader(BaseReader):
    def read(self, content: str) -> list[dict[str, Any]] | dict[str, Any]:
        """Read JSON string content into a list or dictionary."""
        return json.loads(content)
