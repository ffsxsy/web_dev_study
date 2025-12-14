"""日志配置模块 - 使用structlog配置结构化日志"""

import logging
import sys
from typing import Any

import structlog
from structlog.types import Processor

from app.core.config import settings


def setup_logging() -> None:
    """
    配置结构化日志系统
    
    根据环境配置不同的日志格式：
    - 开发环境：彩色控制台输出，便于调试
    - 生产环境：JSON格式输出，便于日志收集和分析
    """
    # 配置标准库logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.LOG_LEVEL.upper()),
    )

    # 配置structlog处理器
    processors: list[Processor] = [
        structlog.contextvars.merge_contextvars,  # 合并上下文变量
        structlog.processors.add_log_level,  # 添加日志级别
        structlog.processors.StackInfoRenderer(),  # 堆栈信息
        structlog.processors.format_exc_info,  # 异常信息格式化
    ]

    # 根据环境选择不同的渲染器
    if settings.is_development:
        # 开发环境：使用彩色控制台输出
        processors.extend([
            structlog.processors.TimeStamper(fmt="iso"),  # ISO时间戳
            structlog.dev.ConsoleRenderer(),  # 彩色控制台渲染
        ])
    else:
        # 生产环境：使用JSON格式输出
        processors.extend([
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),  # JSON渲染
        ])

    # 配置structlog
    structlog.configure(
        processors=processors,
        wrapper_class=structlog.make_filtering_bound_logger(
            getattr(logging, settings.LOG_LEVEL.upper())
        ),
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str | None = None) -> structlog.BoundLogger:
    """
    获取日志记录器
    
    Args:
        name: 日志记录器名称，通常使用模块名
    
    Returns:
        structlog.BoundLogger: 配置好的日志记录器
    """
    return structlog.get_logger(name)


# 应用启动时自动配置日志
setup_logging()

