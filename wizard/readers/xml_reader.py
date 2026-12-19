from typing import Any

import xmltodict

from . import BaseReader


class XMLReader(BaseReader):
    def read(self, content: str) -> list[dict[str, Any]] | dict[str, Any]:
        """Read XML string content into a dictionary."""
        return xmltodict.parse(content)
