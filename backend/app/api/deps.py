"""依赖注入模块 - 认证依赖等"""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import decode_access_token

# OAuth2密码流（用于JWT认证）
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login")


async def get_current_user_id(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> int:
    """
    获取当前用户ID的依赖注入函数
    
    Args:
        token: JWT令牌
        db: 数据库会话
    
    Returns:
        int: 用户ID
    
    Raises:
        HTTPException: 如果令牌无效或用户不存在
    """
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的认证令牌",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id: int | None = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的令牌载荷",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # TODO: 从数据库验证用户是否存在
    # 这里暂时直接返回user_id，后续步骤会完善
    
    return user_id

