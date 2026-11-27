# free signals: https://194-242-56-10.sslip.io/m/gh
from decimal import Decimal
from pydantic.dataclasses import dataclass


@dataclass(frozen=True)
class PositionEntry:
    price: Decimal
    quantity: Decimal
    timestamp: float
