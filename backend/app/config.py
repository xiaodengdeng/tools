from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "Health Report Analyzer"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000
    
    BAIDU_OCR_API_KEY: Optional[str] = None
    BAIDU_OCR_SECRET_KEY: Optional[str] = None
    
    WENXIN_API_KEY: Optional[str] = None
    WENXIN_SECRET_KEY: Optional[str] = None
    
    WECHAT_APP_ID: Optional[str] = None
    WECHAT_APP_SECRET: Optional[str] = None
    
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 10 * 1024 * 1024
    ALLOWED_EXTENSIONS: set = {"jpg", "jpeg", "png", "pdf"}
    
    FILE_CLEANUP_INTERVAL: int = 1800
    API_RATE_LIMIT: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
