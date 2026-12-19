from typing import Any

import yaml

from . import BaseReader


class YAMLReader(BaseReader):
    def read(self, content: str) -> list[dict[str, Any]] | dict[str, Any]:
        """Read YAML string content into a list or dictionary."""
        return yaml.safe_load(content)
