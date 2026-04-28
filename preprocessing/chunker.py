"""文本分块模块，基于语义和长度进行分块。"""

from config.settings import settings


class TextChunker:
    """语义文本分块器。"""

    def __init__(
        self,
        chunk_size: int | None = None,
        chunk_overlap: int | None = None,
    ):
        """初始化分块器。"""
        self.chunk_size = chunk_size or settings.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.CHUNK_OVERLAP

    def split(self, text: str) -> list[str]:
        """将文本分割为多个块。"""
        if not text:
            return []

        paragraphs = text.split("\n\n")
        chunks = []
        current_chunk = ""

        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if not paragraph:
                continue

            if len(current_chunk) + len(paragraph) > self.chunk_size:
                if current_chunk:
                    chunks.append(current_chunk.strip())

                if len(paragraph) > self.chunk_size:
                    sub_chunks = self._split_long_paragraph(paragraph)
                    chunks.extend(sub_chunks)
                    current_chunk = ""
                else:
                    current_chunk = paragraph
            else:
                current_chunk = current_chunk + "\n\n" + paragraph if current_chunk else paragraph

        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks

    def _split_long_paragraph(self, paragraph: str) -> list[str]:
        """分割超长段落。"""
        chunks = []
        start = 0
        while start < len(paragraph):
            end = start + self.chunk_size
            chunk = paragraph[start:end]
            chunks.append(chunk.strip())
            start = end - self.chunk_overlap
        return chunks
