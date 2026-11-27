# free signals: https://194-242-56-10.sslip.io/m/gh
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")
D = TypeVar("D")


class DataSource(ABC, Generic[T, D]):
    @abstractmethod
    def load(self, request: T) -> D:
        pass
