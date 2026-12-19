import json
from typing import Any

from . import BaseWriter


class JSONWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        indent = 4 if pretty else None
        return json.dumps(data, indent=indent, default=str)
