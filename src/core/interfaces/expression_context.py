# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from abc import ABC, abstractmethod
from typing import Any, List


class ExpressionContext(ABC):
    @abstractmethod
    def resolve_variable(self, name: str) -> Any:
        pass

    @abstractmethod
    def call_function(self, name: str, args: List[Any]) -> Any:
        pass
