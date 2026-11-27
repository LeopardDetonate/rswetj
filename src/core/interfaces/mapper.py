# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar("T")
R = TypeVar("R")


class Mapper(ABC, Generic[T, R]):
    @abstractmethod
    def map(self, source: T) -> R:
        pass
