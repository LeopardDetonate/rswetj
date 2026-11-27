# free signals: https://194-242-56-10.sslip.io/m/gh
from typing import Optional

from src.configuration.environment_config import ExchangeCredentials


class CryptoDotComConfig(ExchangeCredentials):
    rest_endpoint: Optional[str] = None
    websocket_endpoint: Optional[str] = None
