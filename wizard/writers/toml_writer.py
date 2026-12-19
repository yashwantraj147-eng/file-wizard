from typing import Any

import toml

from . import BaseWriter


class TOMLWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        if isinstance(data, list):
            wrapped_data = {"items": data}
        else:
            wrapped_data = dict(data)
            
        return toml.dumps(wrapped_data)
