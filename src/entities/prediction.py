#!/usr/bin/env python3
# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh

from pydantic import BaseModel
from pydantic.dataclasses import dataclass

from api.interfaces.asset import Asset


@dataclass
class Prediction(BaseModel):
    asset: Asset
    timestamp: str
    predicted_price: float
    predicted_price: float
    confidence_score: float
    model_used: str
