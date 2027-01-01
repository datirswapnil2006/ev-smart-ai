"""Tests for Phase 3 saved Joblib models and metadata."""

import json
import sys
from pathlib import Path
import joblib

SAVED_DIR = Path(__file__).resolve().parents[1] / "saved_models"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ml.preprocessing import clean_text


def test_saved_artifacts_exist_and_predict():
    required_files = [
        "category_model.joblib",
        "priority_model.joblib",
        "sentiment_model.joblib",
        "vectorizer.joblib",
        "label_encoders.joblib",
        "model_metadata.json",
    ]
    for fname in required_files:
        assert (SAVED_DIR / fname).exists(), f"Missing artifact: {fname}"

    vectorizer = joblib.load(SAVED_DIR / "vectorizer.joblib")
    label_encoders = joblib.load(SAVED_DIR / "label_encoders.joblib")
    cat_model = joblib.load(SAVED_DIR / "category_model.joblib")
    pri_model = joblib.load(SAVED_DIR / "priority_model.joblib")
    sen_model = joblib.load(SAVED_DIR / "sentiment_model.joblib")

    sample = clean_text("My EV is not charging even after connecting the charger.", language="English")
    X = vectorizer.transform([sample])

    cat_idx = cat_model.predict(X)[0]
    pri_idx = pri_model.predict(X)[0]
    sen_idx = sen_model.predict(X)[0]

    cat_label = label_encoders["category"].inverse_transform([cat_idx])[0]
    pri_label = label_encoders["priority"].inverse_transform([pri_idx])[0]
    sen_label = label_encoders["sentiment"].inverse_transform([sen_idx])[0]

    assert cat_label == "Charging Issues"
    assert pri_label in {"Low", "Medium", "High", "Critical"}
    assert sen_label == "Negative"

    # Probability support check
    assert abs(cat_model.predict_proba(X).sum() - 1.0) < 1e-5
    assert abs(pri_model.predict_proba(X).sum() - 1.0) < 1e-5
    assert abs(sen_model.predict_proba(X).sum() - 1.0) < 1e-5

    metadata = json.loads((SAVED_DIR / "model_metadata.json").read_text(encoding="utf-8"))
    assert set(metadata["targets"].keys()) == {"category", "priority", "sentiment"}
