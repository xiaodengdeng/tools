import re
from typing import List, Dict, Any, Optional
from app.models.indicator import Indicator, IndicatorStatus
from app.utils.logger import logger


INDICATOR_REFERENCE_RANGES = {
    "血红蛋白": {"min": 120, "max": 160, "unit": "g/L", "category": "血常规"},
    "白细胞": {"min": 4.0, "max": 10.0, "unit": "×10^9/L", "category": "血常规"},
    "血小板": {"min": 100, "max": 300, "unit": "×10^9/L", "category": "血常规"},
    "红细胞": {"min": 3.5, "max": 5.5, "unit": "×10^12/L", "category": "血常规"},
    "血糖": {"min": 3.9, "max": 6.1, "unit": "mmol/L", "category": "生化指标"},
    "总胆固醇": {"min": 3.0, "max": 5.2, "unit": "mmol/L", "category": "生化指标"},
    "甘油三酯": {"min": 0.4, "max": 1.7, "unit": "mmol/L", "category": "生化指标"},
    "尿酸": {"min": 150, "max": 420, "unit": "μmol/L", "category": "生化指标"},
    "肌酐": {"min": 44, "max": 133, "unit": "μmol/L", "category": "肾功能"},
    "尿素氮": {"min": 2.9, "max": 8.2, "unit": "mmol/L", "category": "肾功能"},
    "谷丙转氨酶": {"min": 0, "max": 40, "unit": "U/L", "category": "肝功能"},
    "谷草转氨酶": {"min": 0, "max": 40, "unit": "U/L", "category": "肝功能"},
}


class IndicatorParser:
    def __init__(self):
        self.patterns = [
            r'([^\d\s]+)\s*[:：]?\s*([\d.]+)\s*([^\d\s]*)',
            r'([^\d\s]+)\s+([\d.]+)\s+([^\d\s]*)',
        ]
    
    def parse_ocr_text(self, ocr_text: str) -> List[Indicator]:
        indicators = []
        lines = ocr_text.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            indicator = self._parse_line(line)
            if indicator:
                indicators.append(indicator)
        
        logger.info(f"解析到 {len(indicators)} 个指标")
        return indicators
    
    def _parse_line(self, line: str) -> Optional[Indicator]:
        for pattern in self.patterns:
            matches = re.findall(pattern, line)
            
            for match in matches:
                name, value, unit = match
                name = name.strip()
                value = value.strip()
                unit = unit.strip()
                
                if name in INDICATOR_REFERENCE_RANGES:
                    ref_data = INDICATOR_REFERENCE_RANGES[name]
                    reference_min = str(ref_data["min"])
                    reference_max = str(ref_data["max"])
                    
                    if not unit:
                        unit = ref_data["unit"]
                    
                    status = self._determine_status(
                        float(value),
                        ref_data["min"],
                        ref_data["max"]
                    )
                    
                    return Indicator(
                        name=name,
                        value=value,
                        unit=unit,
                        reference_min=reference_min,
                        reference_max=reference_max,
                        status=status,
                        category=ref_data["category"]
                    )
        
        return None
    
    def _determine_status(self, value: float, min_val: float, max_val: float) -> IndicatorStatus:
        if value < min_val:
            return IndicatorStatus.LOW
        elif value > max_val:
            return IndicatorStatus.HIGH
        else:
            return IndicatorStatus.NORMAL
    
    def classify_indicators(self, indicators: List[Indicator]) -> Dict[str, List[Indicator]]:
        classified = {}
        
        for indicator in indicators:
            category = indicator.category or "其他"
            if category not in classified:
                classified[category] = []
            classified[category].append(indicator)
        
        return classified


indicator_parser = IndicatorParser()
