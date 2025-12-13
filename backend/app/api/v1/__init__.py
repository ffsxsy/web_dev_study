"""API版本1路由"""

from fastapi import APIRouter

# 创建API v1路由器
api_router = APIRouter(prefix="/api/v1", tags=["v1"])

# TODO: 后续步骤会在这里注册具体的路由
# 例如：api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
