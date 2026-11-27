#!/usr/bin/env python3
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh

from pydantic import BaseModel

from api.interfaces.asset import Asset


class SocialMediaTrend(BaseModel):
    platform: str
    asset: Asset
    year_week: str
    sentiment_score: float
    tweet_count: int
    trend_score: float
