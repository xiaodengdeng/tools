import os
import uuid
import aiofiles
from pathlib import Path
from typing import Optional, Tuple
from app.config import settings
from app.utils.logger import logger


class FileHandler:
    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(exist_ok=True)
    
    def validate_file(self, filename: str, file_size: int) -> Tuple[bool, Optional[str]]:
        extension = filename.rsplit('.', 1)[-1].lower()
        
        if extension not in settings.ALLOWED_EXTENSIONS:
            return False, f"不支持的文件格式: {extension}，仅支持 {', '.join(settings.ALLOWED_EXTENSIONS)}"
        
        if file_size > settings.MAX_FILE_SIZE:
            return False, f"文件大小超过限制: {file_size / 1024 / 1024:.2f}MB，最大允许 {settings.MAX_FILE_SIZE / 1024 / 1024}MB"
        
        return True, None
    
    async def save_file(self, file_content: bytes, filename: str) -> str:
        file_id = str(uuid.uuid4())
        extension = filename.rsplit('.', 1)[-1].lower()
        saved_filename = f"{file_id}.{extension}"
        file_path = self.upload_dir / saved_filename
        
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(file_content)
        
        logger.info(f"文件已保存: {saved_filename}")
        return file_id
    
    def get_file_path(self, file_id: str) -> Optional[Path]:
        files = list(self.upload_dir.glob(f"{file_id}.*"))
        if files:
            return files[0]
        return None
    
    def delete_file(self, file_id: str) -> bool:
        file_path = self.get_file_path(file_id)
        if file_path and file_path.exists():
            os.remove(file_path)
            logger.info(f"文件已删除: {file_id}")
            return True
        return False
    
    def cleanup_old_files(self, max_age_seconds: int = 1800):
        import time
        current_time = time.time()
        
        for file_path in self.upload_dir.glob("*"):
            if file_path.is_file():
                file_age = current_time - file_path.stat().st_mtime
                if file_age > max_age_seconds:
                    os.remove(file_path)
                    logger.info(f"清理过期文件: {file_path.name}")


file_handler = FileHandler()
