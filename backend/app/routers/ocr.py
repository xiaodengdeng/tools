from fastapi import APIRouter, HTTPException
from app.models.base import BaseResponse
from app.models.ocr import OCRRequest, OCRResponse
from app.services.baidu_ocr import baidu_ocr_service
from app.utils.file_handler import file_handler
from app.utils.validator import validator
from app.utils.logger import logger

router = APIRouter()

MOCK_MODE = True


@router.post("/recognize", response_model=BaseResponse[OCRResponse])
async def recognize_ocr(request: OCRRequest):
    try:
        if not validator.validate_file_id(request.file_id):
            raise HTTPException(status_code=400, detail="无效的文件ID")
        
        file_path = file_handler.get_file_path(request.file_id)
        if not file_path:
            raise HTTPException(status_code=404, detail="文件不存在")
        
        if MOCK_MODE or not baidu_ocr_service.api_key:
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
            
            response_data = OCRResponse(
                ocr_result=mock_ocr_result,
                confidence=0.95,
                tables=None
            )
            
            return BaseResponse(data=response_data)
        
        ocr_result = await baidu_ocr_service.recognize_general(str(file_path))
        
        ocr_text, confidence, tables = baidu_ocr_service.parse_ocr_result(ocr_result)
        
        if confidence < 0.8:
            logger.warning(f"OCR识别置信度较低: {confidence}")
        
        response_data = OCRResponse(
            ocr_result=ocr_text,
            confidence=confidence,
            tables=tables
        )
        
        logger.info(f"OCR识别成功: file_id={request.file_id}, confidence={confidence}")
        return BaseResponse(data=response_data)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"OCR识别异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"OCR识别失败: {str(e)}")
