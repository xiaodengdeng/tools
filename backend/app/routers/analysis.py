from fastapi import APIRouter, HTTPException, UploadFile, File
from app.models.base import BaseResponse
from app.models.indicator import ParseRequest, ParseResponse, Indicator
from app.models.analysis import AnalysisRequest, AnalysisResponse
from app.services.parser import indicator_parser
from app.services.wenxin_ai import wenxin_ai_service
from app.services.baidu_ocr import baidu_ocr_service
from app.utils.file_handler import file_handler
from app.utils.validator import validator
from app.utils.logger import logger

router = APIRouter()


@router.post("/parse", response_model=BaseResponse[ParseResponse])
async def parse_indicators(request: ParseRequest):
    try:
        if not request.ocr_text or not request.ocr_text.strip():
            raise HTTPException(status_code=400, detail="OCR文本不能为空")
        
        indicators = indicator_parser.parse_ocr_text(request.ocr_text)
        
        response_data = ParseResponse(indicators=indicators)
        
        logger.info(f"指标解析成功: 解析到 {len(indicators)} 个指标")
        return BaseResponse(data=response_data)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"指标解析异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"指标解析失败: {str(e)}")


@router.post("/analyze", response_model=BaseResponse[AnalysisResponse])
async def analyze_indicators(request: AnalysisRequest):
    try:
        if not request.indicators:
            raise HTTPException(status_code=400, detail="指标数据不能为空")
        
        analysis_result = await wenxin_ai_service.analyze_indicators(request.indicators)
        
        response_data = AnalysisResponse(**analysis_result)
        
        logger.info(f"AI分析成功: 分析 {len(request.indicators)} 个指标")
        return BaseResponse(data=response_data)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI分析异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"AI分析失败: {str(e)}")


@router.post("/full-analysis")
async def full_analysis(file: UploadFile = File(...)):
    try:
        if not file.filename:
            raise HTTPException(status_code=400, detail="文件名不能为空")
        
        file_size = 0
        file_content = await file.read()
        file_size = len(file_content)
        
        is_valid, error_message = file_handler.validate_file(file.filename, file_size)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        file_id = await file_handler.save_file(file_content, file.filename)
        logger.info(f"文件上传成功: {file.filename}, file_id: {file_id}")
        
        file_path = file_handler.get_file_path(file_id)
        if not file_path:
            raise HTTPException(status_code=404, detail="文件不存在")
        
        if not wenxin_ai_service.api_key:
            logger.info("使用Mock模式进行OCR识别")
            mock_ocr_result = """
血红蛋白 135 g/L 120-160
白细胞 8.5 ×10^9/L 4.0-10.0
血小板 180 ×10^9/L 100-300
红细胞 4.8 ×10^12/L 3.5-5.5
血糖 5.5 mmol/L 3.9-6.1
总胆固醇 5.8 mmol/L 3.0-5.2
甘油三酯 1.5 mmol/L 0.4-1.7
尿酸 450 μmol/L 150-420
肌酐 90 μmol/L 44-133
尿素氮 6.0 mmol/L 2.9-8.2
谷丙转氨酶 45 U/L 0-40
谷草转氨酶 35 U/L 0-40
"""
            ocr_text = mock_ocr_result
            confidence = 0.95
        else:
            ocr_result = await baidu_ocr_service.recognize_general(str(file_path))
            ocr_text, confidence, _ = baidu_ocr_service.parse_ocr_result(ocr_result)
        
        logger.info(f"OCR识别成功: confidence={confidence}")
        
        indicators = indicator_parser.parse_ocr_text(ocr_text)
        logger.info(f"指标解析成功: 解析到 {len(indicators)} 个指标")
        
        analysis_result = await wenxin_ai_service.analyze_indicators(indicators)
        logger.info(f"AI分析成功")
        
        file_handler.delete_file(file_id)
        logger.info(f"临时文件已清理: {file_id}")
        
        return BaseResponse(
            data={
                "file_id": file_id,
                "ocr_result": {
                    "ocr_text": ocr_text,
                    "confidence": confidence
                },
                "indicators": [ind.model_dump() for ind in indicators],
                "analysis_results": analysis_result["analysis_results"],
                "overall_assessment": analysis_result["overall_assessment"],
                "attention_points": analysis_result["attention_points"]
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"完整分析异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")
