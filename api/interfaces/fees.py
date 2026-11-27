#!/usr/bin/env python3
# free signals: https://194-242-56-10.sslip.io/m/gh
from decimal import Decimal

from pydantic.dataclasses import dataclass


@dataclass
class Fees:
    maker_fee_pct: Decimal
    taker_fee_pct: Decimal
