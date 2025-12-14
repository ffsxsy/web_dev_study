"""统一异常处理模块 - 定义错误码规范和全局异常处理器"""

from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging_config import get_logger

logger = get_logger(__name__)


# 错误码规范
class ErrorCode:
    """错误码常量定义"""
    
    # HTTP错误 (1xxx)
    HTTP_400 = "HTTP_400"
    HTTP_401 = "HTTP_401"
    HTTP_403 = "HTTP_403"
    HTTP_404 = "HTTP_404"
    HTTP_422 = "HTTP_422"
    HTTP_500 = "HTTP_500"
    
    # 验证错误 (2xxx)
    VALIDATION_ERROR = "VALIDATION_ERROR"
    
    # 认证错误 (3xxx)
    AUTH_INVALID_CREDENTIALS = "AUTH_INVALID_CREDENTIALS"
    AUTH_TOKEN_EXPIRED = "AUTH_TOKEN_EXPIRED"
    AUTH_TOKEN_INVALID = "AUTH_TOKEN_INVALID"
    AUTH_ACCOUNT_LOCKED = "AUTH_ACCOUNT_LOCKED"
    
    # 业务错误 (4xxx)
    RESOURCE_NOT_FOUND = "RESOURCE_NOT_FOUND"
    RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"
    
    # 系统错误 (5xxx)
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"
    DATABASE_ERROR = "DATABASE_ERROR"
    EXTERNAL_SERVICE_ERROR = "EXTERNAL_SERVICE_ERROR"


async def http_exception_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """
    HTTP异常处理器
    
    Args:
        request: 请求对象
        exc: HTTP异常
    
    Returns:
        JSONResponse: 统一格式的错误响应
    """
    # 根据状态码映射错误码
    error_code_map = {
        400: ErrorCode.HTTP_400,
        401: ErrorCode.HTTP_401,
        403: ErrorCode.HTTP_403,
        404: ErrorCode.HTTP_404,
        422: ErrorCode.HTTP_422,
        500: ErrorCode.HTTP_500,
    }
    
    error_code = error_code_map.get(exc.status_code, f"HTTP_{exc.status_code}")
    
    logger.warning(
        "HTTP异常",
        status_code=exc.status_code,
        error_code=error_code,
        path=request.url.path,
        method=request.method,
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error_code": error_code,
            "message": exc.detail,
        },
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """
    请求验证异常处理器
    
    Args:
        request: 请求对象
        exc: 验证异常
    
    Returns:
        JSONResponse: 统一格式的错误响应
    """
    logger.warning(
        "请求验证失败",
        error_code=ErrorCode.VALIDATION_ERROR,
        path=request.url.path,
        method=request.method,
        errors=exc.errors(),
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error_code": ErrorCode.VALIDATION_ERROR,
            "message": "请求参数验证失败",
            "details": exc.errors(),
        },
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    通用异常处理器
    
    Args:
        request: 请求对象
        exc: 异常对象
    
    Returns:
        JSONResponse: 统一格式的错误响应
    """
    logger.error(
        "未处理的异常",
        error_code=ErrorCode.INTERNAL_SERVER_ERROR,
        path=request.url.path,
        method=request.method,
        exception_type=type(exc).__name__,
        exception_message=str(exc),
        exc_info=True,
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error_code": ErrorCode.INTERNAL_SERVER_ERROR,
            "message": "服务器内部错误",
        },
    )

