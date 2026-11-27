# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from typing import Any

from pydantic import ConfigDict
from pydantic.dataclasses import dataclass


@dataclass(config=ConfigDict(arbitrary_types_allowed=True))
class MapperSocketMessage:
    action: str
    mapper: Any
