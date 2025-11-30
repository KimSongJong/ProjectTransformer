"""Core application service orchestrating preprocessing, model, and storage."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List

from . import config
from .preprocessing import build_preprocessor, strip_accents
from .sentiment_model import infer_sentiment
from .storage import fetch_history, insert_sentiment, init_db


@dataclass
class ClassificationResult:
    text: str
    sentiment: str
    score: float
    raw_label: str


class SentimentService:
    def __init__(self, preprocessor: Callable[[str], str] | None = None, db_path: Path | None = None) -> None:
        self.preprocess = preprocessor or build_preprocessor()
        # Sort by length descending to prioritize longer phrases
        self._positive_ascii = sorted([strip_accents(kw) for kw in config.POSITIVE_KEYWORDS], key=len, reverse=True)
        self._negative_ascii = sorted([strip_accents(kw) for kw in config.NEGATIVE_KEYWORDS], key=len, reverse=True)
        self._neutral_ascii = sorted([strip_accents(kw) for kw in config.NEUTRAL_KEYWORDS], key=len, reverse=True)
        self.db_path = db_path or config.DB_PATH
        init_db(self.db_path)

    def validate(self, text: str) -> str:
        stripped = text.strip()
        if len(stripped) < config.MIN_TEXT_LEN:
            raise ValueError("Câu nhập phải có ít nhất 5 ký tự.")
        if len(stripped) > config.MAX_TEXT_LEN:
            raise ValueError("Câu quá dài, vui lòng rút gọn (<120 ký tự).")
        return stripped

    def _apply_keyword_rules(self, normalized_ascii: str) -> str | None:
        for keyword in self._positive_ascii:
            if keyword in normalized_ascii:
                return "POSITIVE"
        for keyword in self._negative_ascii:
            if keyword in normalized_ascii:
                return "NEGATIVE"
        for keyword in self._neutral_ascii:
            if keyword in normalized_ascii:
                return "NEUTRAL"
        return None

    def classify(self, text: str) -> ClassificationResult:
        validated = self.validate(text)
        processed = self.preprocess(validated)
        normalized_ascii = strip_accents(processed)
        keyword_label = self._apply_keyword_rules(normalized_ascii)

        raw = infer_sentiment(processed)
        score = float(raw.get("score", 0))
        label = raw.get("label", "NEUTRAL").upper()

        final_label = keyword_label or self._decide_label(label, score)
        insert_sentiment(validated, final_label, score, path=self.db_path)
        return ClassificationResult(text=validated, sentiment=final_label, score=score, raw_label=label)

    def _decide_label(self, label: str, score: float) -> str:
        if score < config.NEUTRAL_SCORE_THRESHOLD:
            return "NEUTRAL"
        if label not in {"POSITIVE", "NEGATIVE"}:
            return "NEUTRAL"
        return label

    def history(self) -> List[Dict[str, str]]:
        rows = fetch_history(path=self.db_path)
        payload: List[Dict[str, str]] = []
        for text, sentiment, score, timestamp in rows:
            payload.append(
                {
                    "text": text,
                    "sentiment": sentiment,
                    "score": f"{score:.2f}",
                    "timestamp": timestamp,
                }
            )
        return payload


def build_service(db_path: Path | None = None) -> SentimentService:
    return SentimentService(db_path=db_path)
