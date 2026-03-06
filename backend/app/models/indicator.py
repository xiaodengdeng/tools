from pydantic import BaseModel
from typing import Optional
from enum import Enum


class IndicatorStatus(str, Enum):
    NORMAL = "normal"
    HIGH = "high"
    LOW = "low"


class Indicator(BaseModel):
    name: str
    value: str
    unit: str
    reference_min: str
    reference_max: str
    status: IndicatorStatus
    category: Optional[str] = None


class ParseRequest(BaseModel):
    ocr_text: str


class ParseResponse(BaseModel):
    indicators: list[Indicator]
