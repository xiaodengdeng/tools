from pydantic import BaseModel
from typing import Optional


class WeChatLoginRequest(BaseModel):
    code: str


class WeChatLoginResponse(BaseModel):
    token: str
    openid: str
    nickname: Optional[str] = None
    avatar: Optional[str] = None
