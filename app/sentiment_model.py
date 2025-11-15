"""Model loader that wraps Hugging Face pipeline for reuse."""
from __future__ import annotations

from functools import lru_cache
from typing import Any, Dict, List

from transformers import pipeline

from .config import MODEL_NAME


@lru_cache(maxsize=1)
def get_pipeline():
    """Load the transformer pipeline once and reuse across the app."""
    return pipeline("sentiment-analysis", model=MODEL_NAME)


def infer_sentiment(text: str) -> Dict[str, Any]:
    clf = get_pipeline()
    predictions: List[Dict[str, Any]] = clf(text)
    return predictions[0]
