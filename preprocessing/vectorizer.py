"""向量化存储模块，使用 Chroma 内存模式。"""

import uuid
import chromadb
from loguru import logger

from config.settings import settings


class VectorStore:
    """Chroma 向量存储封装类。"""

    def __init__(self):
        """初始化向量存储。"""
        self._client = None
        self._collection = None

    @property
    def client(self):
        """懒加载 Chroma 客户端。"""
        if self._client is None:
            self._client = chromadb.Client()
        return self._client

    @property
    def collection(self):
        """懒加载集合。"""
        if self._collection is None:
            self._collection = self.client.get_or_create_collection(
                name=settings.CHROMA_COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"},
            )
        return self._collection

    def add_chunks(self, chunks: list[str], metadata: dict | None = None):
        """向向量存储添加文本块。"""
        if not chunks:
            return

        ids = [str(uuid.uuid4()) for _ in chunks]
        default_meta = metadata or {"source": "unknown"}
        self.collection.add(
            documents=chunks,
            ids=ids,
            metadatas=[default_meta] * len(chunks),
        )
        logger.info(f"已添加 {len(chunks)} 个文本块到向量存储")

    def query(self, query_text: str, top_k: int | None = None) -> list[dict]:
        """查询相似文本块。"""
        n_results = top_k or settings.RAG_TOP_K

        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
        )

        docs = results.get("documents", [[]])[0]
        ids = results.get("ids", [[]])[0]
        distances = results.get("distances", [[]])[0]

        return [
            {
                "id": doc_id,
                "content": doc,
                "distance": distance,
            }
            for doc_id, doc, distance in zip(ids, docs, distances)
        ]

    def delete_collection(self, collection_name: str | None = None):
        """删除集合。"""
        name = collection_name or settings.CHROMA_COLLECTION_NAME
        try:
            self.client.delete_collection(name=name)
            self._collection = None
            logger.info(f"已删除集合: {name}")
        except Exception:
            pass
