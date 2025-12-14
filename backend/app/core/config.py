"""配置管理模块 - 使用pydantic-settings读取环境变量"""

from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置类"""

    # 环境配置
    ENVIRONMENT: Literal["development", "production"] = Field(
        default="development",
        description="运行环境：development（开发）或production（生产）",
    )
    DEBUG: bool = Field(
        default=True,
        description="调试模式：开发环境为True，生产环境为False",
    )

    # 数据库配置
    DATABASE_URL: str = Field(
        default="sqlite+aiosqlite:///./router_web.db",
        description="数据库连接URL",
    )

    # JWT配置
    SECRET_KEY: str = Field(
        default="your-secret-key-change-in-production",
        description="JWT密钥，生产环境必须使用强随机密钥",
        min_length=32,
    )
    ALGORITHM: str = Field(
        default="HS256",
        description="JWT算法",
    )
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=15,
        description="访问令牌过期时间（分钟）",
        gt=0,
    )

    # CORS配置
    CORS_ORIGINS: list[str] = Field(
        default=["http://localhost:5173", "http://localhost:3000"],
        description="允许的CORS源列表",
    )

    # 日志配置
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO",
        description="日志级别",
    )

    @field_validator("DEBUG", mode="before")
    @classmethod
    def validate_debug(cls, v: str | bool) -> bool:
        """将字符串转换为布尔值"""
        if isinstance(v, bool):
            return v
        if isinstance(v, str):
            return v.lower() in ("true", "1", "yes", "on")
        return False

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v: str | list[str]) -> list[str]:
        """解析CORS_ORIGINS（支持JSON字符串或列表）"""
        if isinstance(v, list):
            return v
        if isinstance(v, str):
            # 尝试解析JSON数组
            import json
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                # 如果不是JSON，按逗号分割
                return [origin.strip() for origin in v.split(",") if origin.strip()]
        return []

    @property
    def is_development(self) -> bool:
        """是否为开发环境"""
        return self.ENVIRONMENT == "development"

    @property
    def is_production(self) -> bool:
        """是否为生产环境"""
        return self.ENVIRONMENT == "production"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",  # 忽略未定义的配置项
    )


# 创建全局配置实例
settings = Settings()

