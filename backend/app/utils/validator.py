import re
from typing import Any, Optional


class Validator:
    @staticmethod
    def validate_file_id(file_id: str) -> bool:
        uuid_pattern = re.compile(
            r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$',
            re.IGNORECASE
        )
        return bool(uuid_pattern.match(file_id))
    
    @staticmethod
    def validate_wechat_code(code: str) -> bool:
        return bool(code and len(code) > 0)
    
    @staticmethod
    def sanitize_text(text: str) -> str:
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @staticmethod
    def validate_indicator_value(value: str) -> bool:
        if not value:
            return False
        pattern = re.compile(r'^[\d.]+$')
        return bool(pattern.match(value))
    
    @staticmethod
    def extract_numbers(text: str) -> list:
        pattern = re.compile(r'\d+\.?\d*')
        return pattern.findall(text)


validator = Validator()
