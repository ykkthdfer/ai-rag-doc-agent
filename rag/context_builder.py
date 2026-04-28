"""上下文拼接模块。"""

from loguru import logger


class ContextBuilder:
    """上下文构建器，将检索到的文档块拼接为 LLM 可用的上下文。"""

    def __init__(self, max_context_length: int = 4000):
        """初始化上下文构建器。"""
        self.max_context_length = max_context_length

    def build(self, chunks: list[dict]) -> str:
        """将文档块拼接为上下文文本。"""
        if not chunks:
            return ""

        context_parts = []
        total_length = 0

        for chunk in chunks:
            content = chunk.get("content", "")
            if not content:
                continue

            if total_length + len(content) > self.max_context_length:
                remaining = self.max_context_length - total_length
                if remaining > 100:
                    context_parts.append(content[:remaining])
                break

            context_parts.append(content)
            total_length += len(content)

        result = "\n\n---\n\n".join(context_parts)
        logger.info(f"构建上下文，总长度: {len(result)}")
        return result

    def build_with_sources(self, chunks: list[dict]) -> tuple[str, list[str]]:
        """构建上下文并返回来源列表。"""
        context = self.build(chunks)
        sources = [f"文档块 {i+1}: {chunk.get('id', 'unknown')}"
                   for i, chunk in enumerate(chunks)
                   if chunk.get("content")]
        return context, sources
