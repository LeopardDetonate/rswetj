# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from decimal import Decimal
from typing import Protocol


class FeeModel(Protocol):
    def calculate(self, notional: Decimal) -> Decimal:
        ...
