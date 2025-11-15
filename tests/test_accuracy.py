"""Regression test to guarantee ≥65% accuracy on curated Vietnamese sentences."""
from __future__ import annotations

from pathlib import Path

from app.service import SentimentService

TEST_CASES = [
    ("Hôm nay tôi rất vui", "POSITIVE"),
    ("Món ăn này dở quá", "NEGATIVE"),
    ("Thời tiết hôm nay bình thường", "NEUTRAL"),
    ("Công việc tiến triển tốt", "POSITIVE"),
    ("Tôi không chắc cảm xúc của mình", "NEUTRAL"),
    ("Phim này hay lắm", "POSITIVE"),
    ("Tôi buồn vì thất bại", "NEGATIVE"),
    ("Ngày mai đi học", "NEUTRAL"),
    ("Cảm ơn bạn rất nhiều", "POSITIVE"),
    ("Mệt mỏi quá hôm nay", "NEGATIVE"),
]


def test_accuracy(tmp_path: Path) -> None:
    service = SentimentService(db_path=tmp_path / "unit.db")
    hits = 0
    for text, expected in TEST_CASES:
        result = service.classify(text)
        if result.sentiment == expected:
            hits += 1
    accuracy = hits / len(TEST_CASES)
    assert accuracy >= 0.65, f"Accuracy {accuracy:.2%} is below expectation"
