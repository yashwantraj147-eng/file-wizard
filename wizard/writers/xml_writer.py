from typing import Any

import xmltodict

from . import BaseWriter


class XMLWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        if isinstance(data, list):
            wrapped_data = {"root": {"item": data}}
        else:
            if len(data) == 1:
                wrapped_data = data
            else:
                wrapped_data = {"root": data}
                
        return xmltodict.unparse(wrapped_data, pretty=pretty)
