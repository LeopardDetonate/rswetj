# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class DictSerializable(Protocol):
    def to_dict(self) -> dict[str, Any]:
        ...
