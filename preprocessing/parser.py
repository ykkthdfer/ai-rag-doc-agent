"""文档解析器，支持 PDF/Word/TXT 格式。"""

import os
from pathlib import Path
from io import BytesIO
from fastapi import UploadFile
from loguru import logger

from pypdf import PdfReader
from docx import Document as DocxDocument


class DocumentParser:
    """多格式文档解析器。"""

    SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt"}

    def __init__(self):
        """初始化文档解析器。"""
        self._cleaner = None

    async def parse_upload(self, file: UploadFile) -> str:
        """解析上传的文件对象。"""
        content = await file.read()
        filename = file.filename or ""
        ext = Path(filename).suffix.lower()

        if ext == ".pdf":
            return self.parse_pdf(BytesIO(content))
        elif ext in {".docx", ".doc"}:
            return self.parse_docx(BytesIO(content))
        elif ext == ".txt":
            return self.parse_txt(content)
        else:
            raise ValueError(f"不支持的文件格式: {ext}")

    def parse_file(self, file_path: str | Path) -> str:
        """解析本地文件。"""
        path = Path(file_path)
        ext = path.suffix.lower()

        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        if ext == ".pdf":
            return self.parse_pdf(path)
        elif ext in {".docx", ".doc"}:
            return self.parse_docx(path)
        elif ext == ".txt":
            return self.parse_txt(path.read_bytes())
        else:
            raise ValueError(f"不支持的文件格式: {ext}")

    def parse_pdf(self, source: BytesIO | Path) -> str:
        """解析 PDF 文件。"""
        reader = PdfReader(source)
        text_parts = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_parts.append(text)
        result = "\n\n".join(text_parts)
        return self._clean_text(result)

    def parse_docx(self, source: BytesIO | Path) -> str:
        """解析 Word 文件。"""
        doc = DocxDocument(source)
        text_parts = []
        for paragraph in doc.paragraphs:
            text_parts.append(paragraph.text)
        result = "\n\n".join(text_parts)
        return self._clean_text(result)

    def parse_txt(self, content: bytes) -> str:
        """解析 TXT 文件。"""
        text = content.decode("utf-8", errors="ignore")
        return self._clean_text(text)

    def _clean_text(self, text: str) -> str:
        """清洗文本。"""
        if not self._cleaner:
            from preprocessing.cleaner import TextCleaner
            self._cleaner = TextCleaner()
        return self._cleaner.clean(text)

    def chunk(self, text: str) -> list[str]:
        """将文本分块。"""
        if not self._cleaner:
            from preprocessing.chunker import TextChunker
        return self._get_chunker().split(text)

    def _get_chunker(self):
        """获取分块器实例。"""
        from preprocessing.chunker import TextChunker
        return TextChunker()
