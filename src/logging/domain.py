# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from enum import Enum


class LogDomain(str, Enum):
    APPLICATION = 'application'
    TRADING = 'trading'
    AUDIT = 'audit'
    AGENT = 'agent'
