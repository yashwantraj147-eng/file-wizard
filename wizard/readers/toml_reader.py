from typing import Any

import toml

from . import BaseReader


class TOMLReader(BaseReader):
    def read(self, content: str) -> list[dict[str, Any]] | dict[str, Any]:
        """Read TOML string content into a dictionary."""
        return toml.loads(content)
