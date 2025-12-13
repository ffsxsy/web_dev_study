"""开发环境启动脚本 - 使用uvicorn启动应用，开发模式启用reload"""

import uvicorn

from app.core.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,  # 开发模式启用自动重载
        log_level=settings.LOG_LEVEL.lower(),
    )

