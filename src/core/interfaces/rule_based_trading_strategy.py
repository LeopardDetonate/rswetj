# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from abc import ABC

from src.core.interfaces.trading_strategy import TradingStrategy


class RuleBasedTradingStrategy(TradingStrategy, ABC):
    pass
