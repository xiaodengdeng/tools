from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.base import BaseResponse
from app.models.upload import UploadResponse
from app.utils.file_handler import file_handler
from app.utils.logger import logger

router = APIRouter()


@router.post("/report", response_model=BaseResponse[UploadResponse])
async def upload_report(file: UploadFile = File(...)):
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
        
        file_url = f"/uploads/{file_id}"
        
        response_data = UploadResponse(
            file_id=file_id,
            file_url=file_url
        )
        
        logger.info(f"文件上传成功: {file.filename}, file_id: {file_id}")
        return BaseResponse(data=response_data)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"文件上传异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"文件上传失败: {str(e)}")
