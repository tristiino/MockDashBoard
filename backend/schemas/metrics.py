from pydantic import BaseModel
from typing import List, Literal

Interval = Literal["day","week","month"]

class PassRatePoint(BaseModel):
    ts: str
    pass_rate: float
    executed: int

class TimeSeriesDTO(BaseModel):
    series: List[PassRatePoint]
    interval: Interval

class CategoricalItem(BaseModel):
    label: str
    failed: int
    executed: int

class CategoricalSeriesDTO(BaseModel):
    dimension: str
    items: List[CategoricalItem]