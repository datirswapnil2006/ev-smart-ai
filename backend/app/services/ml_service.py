"""Singleton ML prediction service loaded at FastAPI startup."""

from __future__ import annotations

import json
from typing import Any, Dict, Optional

from app.config import settings
from app.ml.prediction_engine import EVPredictionEngine

_engine: Optional[EVPredictionEngine] = None


def get_prediction_engine() -> EVPredictionEngine:
    global _engine
    if _engine is None:
        _engine = EVPredictionEngine(models_dir=settings.MODELS_DIR)
        _engine.load_models()
    return _engine


def load_model_metadata() -> Optional[Dict[str, Any]]:
    meta_path = settings.MODELS_DIR / "model_metadata.json"
    if not meta_path.exists():
        return None
    return json.loads(meta_path.read_text(encoding="utf-8"))
