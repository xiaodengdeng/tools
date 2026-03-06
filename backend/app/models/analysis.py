from pydantic import BaseModel
from typing import List
from app.models.indicator import Indicator


class IndicatorAnalysis(BaseModel):
    indicator_name: str
    current_value: str
    reference_range: str
    severity: str
    health_impact: str
    suggestions: List[str]


class AnalysisRequest(BaseModel):
    indicators: List[Indicator]


class AnalysisResponse(BaseModel):
    analysis_results: List[IndicatorAnalysis]
    overall_assessment: str
    attention_points: List[str]
