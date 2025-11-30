"""Utilities for light-weight Vietnamese text preprocessing."""
from __future__ import annotations

import re
import unicodedata
from typing import Callable

try:
    from underthesea import word_tokenize  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    word_tokenize = None  # type: ignore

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
}

MULTI_SPACE_RE = re.compile(r"\s+")


def strip_accents(text: str) -> str:
    """Return a simplified ASCII representation used for keyword rules."""
    normalized = unicodedata.normalize("NFD", text)
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


def normalize_text(text: str) -> str:
    """Basic normalization: lowercase, fix spacing, replace shorthand tokens."""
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
    """Tokenize Vietnamese sentences when underthesea is available."""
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
