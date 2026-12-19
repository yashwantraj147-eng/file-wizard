from typing import Any

import yaml

from . import BaseWriter


class YAMLWriter(BaseWriter):
    def write(self, data: list[dict[str, Any]] | dict[str, Any], pretty: bool = False) -> str:
        return yaml.dump(data, default_flow_style=False, sort_keys=False)
