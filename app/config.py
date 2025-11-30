"""Central configuration for the Vietnamese sentiment project."""
from __future__ import annotations

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "sentiments.db"
MODEL_NAME = "distilbert-base-multilingual-cased"
HISTORY_LIMIT = 50
MIN_TEXT_LEN = 5
MAX_TEXT_LEN = 120
NEUTRAL_SCORE_THRESHOLD = 0.55
POSITIVE_KEYWORDS = {
    "tuyet", "tuyệt", "hay", "vui", "rat vui", "rất vui", "cam on", "cảm ơn",
    "tuyet voi", "tuyệt vời", "tot", "tốt", "hay lam", "hay lắm",
}
NEGATIVE_KEYWORDS = {
    "te", "tệ", "chan", "chán", "ghet", "ghét", "met", "mệt",
    "buon", "buồn", "that bai", "thất bại", "do", "dở", "qua te", "quá tệ", "ko thik", "không thích",
    "toi te", "tồi tệ", "rat te", "rất tệ",
}
NEUTRAL_KEYWORDS = {
    "binh thuong", "bình thường", "khong chac", "không chắc", "khong biet", "không biết", 
    "di hoc", "đi học", "binh an", "chac chan", "chắc chắn",
}

# Ensure folders exist when module loads to avoid runtime surprises.
DATA_DIR.mkdir(parents=True, exist_ok=True)
