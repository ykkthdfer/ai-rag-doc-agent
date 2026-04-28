"""向量检索模块。"""

from loguru import logger

from preprocessing.vectorizer import VectorStore


class Retriever:
    """向量检索器，从向量库中检索相关文档块。"""

    def __init__(self):
        """初始化检索器。"""
        self._store = VectorStore()

    def retrieve(self, query: str, top_k: int = 5) -> list[dict]:
        """检索与查询相关的文档块。"""
        results = self._store.query(query, top_k)
        logger.info(f"检索到 {len(results)} 个相关文档块")
        return results

    def retrieve_with_score(
        self, query: str, top_k: int = 5, threshold: float = 1.0
    ) -> list[dict]:
        """检索并过滤低相似度结果。"""
        results = self.retrieve(query, top_k)
        return [r for r in results if r.get("distance", 1.0) < threshold]
