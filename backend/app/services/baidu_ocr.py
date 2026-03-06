import base64
import requests
from typing import Dict, Any, Optional, List
from app.config import settings
from app.utils.logger import logger


class BaiduOCRService:
    def __init__(self):
        self.api_key = settings.BAIDU_OCR_API_KEY
        self.secret_key = settings.BAIDU_OCR_SECRET_KEY
        self.access_token = None
        self.token_url = "https://aip.baidubce.com/oauth/2.0/token"
        self.general_url = "https://aip.baidubce.com/rest/2.0/ocr/v1/general_basic"
        self.table_url = "https://aip.baidubce.com/rest/2.0/solution/v1/form_ocr/request"
    
    async def get_access_token(self) -> str:
        if self.access_token:
            return self.access_token
        
        params = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.secret_key
        }
        
        try:
            response = requests.post(self.token_url, params=params)
            response.raise_for_status()
            result = response.json()
            self.access_token = result.get("access_token")
            logger.info("成功获取百度OCR access_token")
            return self.access_token
        except Exception as e:
            logger.error(f"获取百度OCR access_token失败: {str(e)}")
            raise
    
    async def recognize_general(self, image_path: str) -> Dict[str, Any]:
        try:
            with open(image_path, 'rb') as f:
                image_data = f.read()
            
            image_base64 = base64.b64encode(image_data).decode('utf-8')
            
            token = await self.get_access_token()
            url = f"{self.general_url}?access_token={token}"
            
            params = {
                "image": image_base64,
                "language_type": "CHN_ENG",
                "detect_direction": "true",
                "detect_language": "true",
                "probability": "true"
            }
            
            response = requests.post(url, data=params)
            response.raise_for_status()
            result = response.json()
            
            if "error_code" in result:
                logger.error(f"OCR识别失败: {result.get('error_msg')}")
                raise Exception(result.get('error_msg'))
            
            return result
        
        except Exception as e:
            logger.error(f"OCR识别异常: {str(e)}")
            raise
    
    async def recognize_table(self, image_path: str) -> Dict[str, Any]:
        try:
            with open(image_path, 'rb') as f:
                image_data = f.read()
            
            image_base64 = base64.b64encode(image_data).decode('utf-8')
            
            token = await self.get_access_token()
            url = f"{self.table_url}?access_token={token}"
            
            params = {
                "image": image_base64
            }
            
            response = requests.post(url, data=params)
            response.raise_for_status()
            result = response.json()
            
            if "error_code" in result:
                logger.error(f"表格识别失败: {result.get('error_msg')}")
                raise Exception(result.get('error_msg'))
            
            return result
        
        except Exception as e:
            logger.error(f"表格识别异常: {str(e)}")
            raise
    
    def parse_ocr_result(self, ocr_result: Dict[str, Any]) -> tuple[str, float, Optional[List[Dict]]]:
        words_result = ocr_result.get("words_result", [])
        
        text_lines = []
        total_confidence = 0.0
        
        for item in words_result:
            words = item.get("words", "")
            text_lines.append(words)
            
            probability = item.get("probability", {})
            avg_prob = probability.get("average", 0.0)
            total_confidence += avg_prob
        
        full_text = "\n".join(text_lines)
        avg_confidence = total_confidence / len(words_result) if words_result else 0.0
        
        return full_text, avg_confidence, None


baidu_ocr_service = BaiduOCRService()
