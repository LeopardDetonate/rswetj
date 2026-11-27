# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from pydantic.v1.dataclasses import dataclass

from src.exchange.interfaces.exchange_rest_manager import ExchangeRestManager


@dataclass(config={"arbitrary_types_allowed": True})
class ProviderSocketMessage:
    action: str
    provider: ExchangeRestManager
