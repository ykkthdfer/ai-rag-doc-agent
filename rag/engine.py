"""RAG 问答引擎，整合检索、上下文构建和 LLM。"""

from loguru import logger

from rag.retriever import Retriever
from rag.context_builder import ContextBuilder
from rag.llm_client import LLMClient
from rag.prompt_templates import get_prompt


class RAGEngine:
    """RAG 问答引擎。"""

    def __init__(self):
        """初始化 RAG 引擎。"""
        self.retriever = Retriever()
        self.context_builder = ContextBuilder()
        self.llm_client = LLMClient()

    async def query(self, question: str, top_k: int = 5) -> dict:
        """执行问答查询。"""
        chunks = self.retriever.retrieve(question, top_k)

        if not chunks:
            return {
                "answer": "未找到相关文档内容，无法回答您的问题。",
                "sources": [],
            }

        context, sources = self.context_builder.build_with_sources(chunks)
        prompt = get_prompt("qa", context=context, question=question)

        messages = [{"role": "user", "content": prompt}]
        answer = self.llm_client.chat(messages)

        logger.info(f"问答完成，来源数: {len(sources)}")
        return {"answer": answer, "sources": sources}

    def cleanup(self):
        """清理资源。"""
        self.llm_client.close()
