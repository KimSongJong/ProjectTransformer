
from __future__ import annotations

import re
import unicodedata
from typing import Callable

try:
    from underthesea import word_tokenize  # type: ignore
except Exception:  
    word_tokenize = None  

_NORMALIZE_MAP = {
    "rat": "rất",
    "rất": "rất",
    "qua": "quá",
    "quá": "quá",
    "met": "mệt",
    "mệt": "mệt",
    "met moi": "mệt mỏi",
    "mệt mỏi": "mệt mỏi",
    "chan": "chán",
    "chán": "chán",
    "buon": "buồn",
    "buồn": "buồn",
    "toi": "tôi",
    "tôi": "tôi",
    "ko": "không",
    "khong": "không",
    "không": "không",
    "tot": "tốt",
    "tốt": "tốt",
    "tuyet": "tuyệt",
    "tuyệt": "tuyệt",
    "cam on": "cảm ơn",
    "thik": "thích",
    "cung": "cũng",
    "cx": "cũng",
}

MULTI_SPACE_RE = re.compile(r"\s+")


def strip_accents(text: str) -> str:
    """Trả về một biểu diễn ASCII đơn giản được sử dụng cho các quy tắc từ khóa."""
    normalized = unicodedata.normalize("NFD", text)
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


def normalize_text(text: str) -> str:
    """Chuẩn hóa cơ bản: chuyển thành chữ thường, sửa khoảng trắng, thay thế các từ viết tắt."""
    cleaned = text.strip().lower()
    cleaned = MULTI_SPACE_RE.sub(" ", cleaned)
    ascii_form = strip_accents(cleaned)
    for key, replacement in _NORMALIZE_MAP.items():
        if key in cleaned:
            cleaned = cleaned.replace(key, replacement)
        ascii_key = strip_accents(key)
        if ascii_key in ascii_form:
            cleaned = cleaned.replace(ascii_key, replacement)
            ascii_form = ascii_form.replace(ascii_key, strip_accents(replacement))
    return cleaned


def tokenize(text: str) -> str:
    """Phân tích câu tiếng Việt."""
    if word_tokenize is None:
        return text
    tokens = word_tokenize(text, format="text")
    return tokens


def build_preprocessor() -> Callable[[str], str]:
    """Factory wrapper so callers can inject custom pipelines later."""
    def _process(text: str) -> str:
        normalized = normalize_text(text)
        return tokenize(normalized)

    return _process
