# free signals: https://194-242-56-10.sslip.io/m/gh
from decimal import Decimal
from typing import Protocol

from api.interfaces.asset import Asset
from api.interfaces.trade_action import TradeAction


class SlippageModel(Protocol):
    def apply(self, trade_action: TradeAction, price: Decimal, asset: Asset) -> Decimal:
        ...
