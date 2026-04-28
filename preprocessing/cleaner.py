"""文本清洗模块。"""

import re
from loguru import logger


class TextCleaner:
    """文本清洗器，去除无用字符和格式化文本。"""

    def __init__(self):
        """初始化文本清洗器。"""
        self._patterns = [
            (re.compile(r"\n\s*\n"), "\n\n"),
            (re.compile(r"\t+"), " "),
            (re.compile(r" {2,}"), " "),
            (re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]"), ""),
            (re.compile(r"\ufeff"), ""),
        ]

    def clean(self, text: str) -> str:
        """清洗文本内容。"""
        if not text:
            return ""

        text = text.strip()

        for pattern, replacement in self._patterns:
            text = pattern.sub(replacement, text)

        lines = text.split("\n")
        cleaned_lines = [line.strip() for line in lines if line.strip()]
        return "\n".join(cleaned_lines)
