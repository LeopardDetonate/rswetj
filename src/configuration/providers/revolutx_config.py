# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from typing import Optional

from src.configuration.environment_config import RevolutXCredentials


class RevolutXConfig(RevolutXCredentials):
    """Configuration container for native Revolut X API settings."""

    rest_endpoint: Optional[str] = None
    websocket_endpoint: Optional[str] = None
