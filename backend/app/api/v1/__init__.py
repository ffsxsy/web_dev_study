"""API版本1路由 - 统一管理v1版本的所有API路由"""

from fastapi import APIRouter

# 创建API v1路由器
# prefix="/api/v1" 表示所有路由都会以 /api/v1 开头
# tags=["v1"] 用于在Swagger文档中分组
api_router = APIRouter(prefix="/api/v1", tags=["v1"])


# API版本控制说明：
# - 当前版本：v1
# - 路由前缀：/api/v1
# - 未来如果需要v2版本，可以创建 app/api/v2/__init__.py
# - 在main.py中同时注册多个版本的路由器
#
# 示例（未来v2版本）：
# from app.api.v2 import api_router as v2_router
# app.include_router(v2_router)


# TODO: 后续步骤会在这里注册具体的路由
# 例如：
# from app.api.v1 import auth
# api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
