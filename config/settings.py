"""应用配置管理。"""

from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional


class Settings(BaseSettings):
    """应用配置，从环境变量和 .env 文件读取。"""

    # 应用配置
    APP_NAME: str = "rag-agent-assistant"
    APP_ENV: str = "development"
    DEBUG: bool = False
    SECRET_KEY: str = "change-me-in-production"
    API_PREFIX: str = "/api/v1"

    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 1

    # 智谱 AI 配置
    ZHIPU_API_KEY: str = ""
    ZHIPU_MODEL: str = "glm-4"
    ZHIPU_BASE_URL: str = "https://open.bigmodel.cn/api/paas/v4"

    # Embedding 配置
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    EMBEDDING_DIMENSION: int = 1536

    # 向量数据库配置
    CHROMA_PERSIST_DIRECTORY: str = "./data/chroma"
    CHROMA_COLLECTION_NAME: str = "documents"

    # 文档处理配置
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE_MB: int = 50
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    # RAG 配置
    RAG_TOP_K: int = 5
    RAG_TEMPERATURE: float = 0.7
    RAG_MAX_TOKENS: int = 2048

    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    LOG_FILE: str = "./logs/app.log"

    # CORS 配置
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8501"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }

    @property
    def ALLOWED_ORIGINS_LIST(self) -> list[str]:
        """将逗号分隔的原点字符串转换为列表。"""
        return [
            origin.strip()
            for origin in self.ALLOWED_ORIGINS.split(",")
            if origin.strip()
        ]

    @property
    def UPLOAD_DIR_PATH(self) -> Path:
        """获取上传目录的 Path 对象。"""
        path = Path(self.UPLOAD_DIR)
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def CHROMA_PERSIST_DIR_PATH(self) -> Path:
        """获取 Chroma 持久化目录的 Path 对象。"""
        path = Path(self.CHROMA_PERSIST_DIRECTORY)
        path.mkdir(parents=True, exist_ok=True)
        return path


settings = Settings()
