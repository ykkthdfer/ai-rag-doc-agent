"""错误处理中间件。"""

from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from loguru import logger


async def http_exception_handler(request: Request, exc: HTTPException):
    """处理 HTTP 异常。"""
    logger.error(f"HTTP 异常: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail, "status_code": exc.status_code},
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
):
    """处理请求验证异常。"""
    logger.error(f"验证异常: {exc.errors()}")
    return JSONResponse(
        status_code=422,
        content={
            "error": "请求参数验证失败",
            "details": exc.errors(),
            "status_code": 422,
        },
    )


async def general_exception_handler(request: Request, exc: Exception):
    """处理未捕获的异常。"""
    logger.exception(f"未捕获异常: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": "服务器内部错误", "status_code": 500},
    )
