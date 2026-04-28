"""大模型客户端，对接智谱 AI API。"""

import httpx
from loguru import logger
from tenacity import retry, stop_after_attempt, wait_exponential

from config.settings import settings


class LLMClient:
    """智谱 AI 大模型客户端。"""

    def __init__(self):
        """初始化 LLM 客户端。"""
        self.api_key = settings.ZHIPU_API_KEY
        self.base_url = settings.ZHIPU_BASE_URL
        self.model = settings.ZHIPU_MODEL
        self._client = httpx.Client(
            base_url=self.base_url,
            timeout=60.0,
            headers={"Authorization": f"Bearer {self.api_key}"},
        )

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    def chat(
        self,
        messages: list[dict],
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """发送对话请求并返回结果。"""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature or settings.RAG_TEMPERATURE,
            "max_tokens": max_tokens or settings.RAG_MAX_TOKENS,
        }

        response = self._client.post("/chat/completions", json=payload)
        response.raise_for_status()
        data = response.json()

        if "choices" not in data or not data["choices"]:
            raise ValueError("LLM 响应格式异常")

        result = data["choices"][0]["message"]["content"]
        logger.info(f"LLM 调用成功, token 使用: {data.get('usage', {})}")
        return result

    def close(self):
        """关闭客户端连接。"""
        self._client.close()
