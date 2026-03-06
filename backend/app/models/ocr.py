from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class OCRRequest(BaseModel):
    file_id: str


class OCRResponse(BaseModel):
    ocr_result: str
    confidence: float
    tables: Optional[List[Dict[str, Any]]] = None
