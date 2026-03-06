from fastapi import APIRouter, HTTPException
from app.models.base import BaseResponse
from app.models.auth import WeChatLoginRequest, WeChatLoginResponse
from app.config import settings
from app.utils.logger import logger
import requests
import hashlib
import time
import secrets

router = APIRouter()

MOCK_MODE = True


@router.post("/wechat-login", response_model=BaseResponse[WeChatLoginResponse])
async def wechat_login(request: WeChatLoginRequest):
    try:
        if not request.code:
            raise HTTPException(status_code=400, detail="微信登录code不能为空")
        
        if MOCK_MODE or not settings.WECHAT_APP_ID or not settings.WECHAT_APP_SECRET:
            logger.info("使用Mock模式进行微信登录")
            
            mock_openid = hashlib.md5(request.code.encode()).hexdigest()
            mock_token = secrets.token_urlsafe(32)
            
            response_data = WeChatLoginResponse(
                token=mock_token,
                openid=mock_openid,
                nickname="测试用户",
                avatar="https://via.placeholder.com/100"
            )
            
            return BaseResponse(data=response_data)
        
        url = "https://api.weixin.qq.com/sns/jscode2session"
        params = {
            "appid": settings.WECHAT_APP_ID,
            "secret": settings.WECHAT_APP_SECRET,
            "js_code": request.code,
            "grant_type": "authorization_code"
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        result = response.json()
        
        if "errcode" in result:
            logger.error(f"微信登录失败: {result.get('errmsg')}")
            raise HTTPException(status_code=400, detail=f"微信登录失败: {result.get('errmsg')}")
        
        openid = result.get("openid")
        session_key = result.get("session_key")
        
        token = secrets.token_urlsafe(32)
        
        response_data = WeChatLoginResponse(
            token=token,
            openid=openid,
            nickname=None,
            avatar=None
        )
        
        logger.info(f"用户登录成功: {openid}")
        return BaseResponse(data=response_data)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"微信登录异常: {str(e)}")
        raise HTTPException(status_code=500, detail=f"登录失败: {str(e)}")
