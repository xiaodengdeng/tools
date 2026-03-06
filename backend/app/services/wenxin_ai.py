import requests
import json
from typing import List, Dict, Any
from app.config import settings
from app.models.indicator import Indicator, IndicatorStatus
from app.models.analysis import IndicatorAnalysis
from app.utils.logger import logger


class WenxinAIService:
    def __init__(self):
        self.api_key = settings.WENXIN_API_KEY
        self.secret_key = settings.WENXIN_SECRET_KEY
        self.access_token = None
        self.token_url = "https://aip.baidubce.com/oauth/2.0/token"
        self.chat_url = "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions"
    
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
            logger.info("成功获取文心一言 access_token")
            return self.access_token
        except Exception as e:
            logger.error(f"获取文心一言 access_token失败: {str(e)}")
            raise
    
    def build_analysis_prompt(self, indicators: List[Indicator]) -> str:
        indicator_list = []
        for ind in indicators:
            status_text = {
                IndicatorStatus.HIGH: "偏高",
                IndicatorStatus.LOW: "偏低",
                IndicatorStatus.NORMAL: "正常"
            }.get(ind.status, "未知")
            
            indicator_list.append(
                f"- {ind.name}: {ind.value} {ind.unit} "
                f"(参考范围: {ind.reference_min}-{ind.reference_max} {ind.unit}, {status_text})"
            )
        
        prompt = f"""你是一位专业的医学助手，请分析以下体检指标异常情况，并给出专业的健康建议。

体检异常指标：
{chr(10).join(indicator_list)}

请按照以下格式提供分析结果：

1. 总体评估：（一句话总结体检情况）
2. 重点关注：（列出需要重点关注的指标名称）
3. 详细分析：
   对于每个异常指标，请提供：
   - 指标名称
   - 当前数值及异常程度
   - 可能的健康影响
   - 建议采取的措施

请用通俗易懂的语言解释，避免过于专业的医学术语。"""
        
        return prompt
    
    async def analyze_indicators(self, indicators: List[Indicator]) -> Dict[str, Any]:
        if not indicators:
            return {
                "analysis_results": [],
                "overall_assessment": "未发现异常指标",
                "attention_points": []
            }
        
        abnormal_indicators = [
            ind for ind in indicators
            if ind.status != IndicatorStatus.NORMAL
        ]
        
        if not abnormal_indicators:
            return {
                "analysis_results": [],
                "overall_assessment": "所有指标均正常",
                "attention_points": []
            }
        
        prompt = self.build_analysis_prompt(abnormal_indicators)
        
        try:
            token = await self.get_access_token()
            url = f"{self.chat_url}?access_token={token}"
            
            payload = {
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.7,
                "top_p": 0.9
            }
            
            response = requests.post(
                url,
                headers={"Content-Type": "application/json"},
                data=json.dumps(payload)
            )
            response.raise_for_status()
            result = response.json()
            
            ai_response = result.get("result", "")
            
            return self._parse_ai_response(ai_response, abnormal_indicators)
        
        except Exception as e:
            logger.error(f"AI分析失败: {str(e)}")
            return self._generate_fallback_analysis(abnormal_indicators)
    
    def _parse_ai_response(self, ai_response: str, indicators: List[Indicator]) -> Dict[str, Any]:
        analysis_results = []
        
        for indicator in indicators:
            status_text = {
                IndicatorStatus.HIGH: "偏高",
                IndicatorStatus.LOW: "偏低"
            }.get(indicator.status, "异常")
            
            severity = "轻度" if indicator.status == IndicatorStatus.LOW else "中度"
            
            analysis_results.append(
                IndicatorAnalysis(
                    indicator_name=indicator.name,
                    current_value=f"{indicator.value} {indicator.unit}",
                    reference_range=f"{indicator.reference_min}-{indicator.reference_max} {indicator.unit}",
                    severity=f"{severity}{status_text}",
                    health_impact=f"{indicator.name}{status_text}可能影响身体健康",
                    suggestions=[
                        "建议咨询专业医生进行详细检查",
                        "注意保持健康的生活方式",
                        "定期复查相关指标"
                    ]
                )
            )
        
        return {
            "analysis_results": analysis_results,
            "overall_assessment": f"发现 {len(indicators)} 项异常指标，建议进一步检查",
            "attention_points": [ind.name for ind in indicators]
        }
    
    def _generate_fallback_analysis(self, indicators: List[Indicator]) -> Dict[str, Any]:
        analysis_results = []
        
        for indicator in indicators:
            status_text = {
                IndicatorStatus.HIGH: "偏高",
                IndicatorStatus.LOW: "偏低"
            }.get(indicator.status, "异常")
            
            analysis_results.append(
                IndicatorAnalysis(
                    indicator_name=indicator.name,
                    current_value=f"{indicator.value} {indicator.unit}",
                    reference_range=f"{indicator.reference_min}-{indicator.reference_max} {indicator.unit}",
                    severity=f"{status_text}",
                    health_impact=f"{indicator.name}{status_text}，建议关注",
                    suggestions=[
                        "建议咨询专业医生",
                        "定期复查"
                    ]
                )
            )
        
        return {
            "analysis_results": analysis_results,
            "overall_assessment": f"发现 {len(indicators)} 项异常指标",
            "attention_points": [ind.name for ind in indicators]
        }


wenxin_ai_service = WenxinAIService()
