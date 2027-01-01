"""Unit tests for Phase 2 NLP preprocessing, feature extraction, and leakage prevention."""

import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ml.preprocessing import (
    clean_text,
    tokenize_text,
    preprocess_dataframe,
    prepare_splits_and_features,
)

DATASET_PATH = Path(__file__).resolve().parents[1] / "datasets" / "ev_training_dataset.csv"


def test_preserves_ev_terms_negations_and_percentages():
    msg = "My EV is NOT charging! BMS error P0A80; SOC dropped from 80% to 20% on CCS2 DC."
    cleaned = clean_text(msg, language="English")
    assert "not" in cleaned
    assert "bms" in cleaned
    assert "p0a80" in cleaned
    assert "80%" in cleaned
    assert "ccs2" in cleaned
    assert "dc" in cleaned


def test_preserves_indic_scripts():
    hindi = "मेरी ईवी की बैटरी 80% से 20% तक सिर्फ 25 किमी में खत्म हो जाती है।"
    tamil = "சார்ஜர் இணைத்த பிறகும் என் மின்சார கார் சார்ஜ் ஆகவில்லை."
    cleaned_hi = clean_text(hindi, language="Hindi")
    cleaned_ta = clean_text(tamil, language="Tamil")
    assert "बैटरी" in cleaned_hi
    assert "80%" in cleaned_hi
    assert "சார்ஜ்" in cleaned_ta
    assert len(tokenize_text(hindi, language="Hindi")) >= 5


def test_preprocess_dataframe_removes_duplicates_and_empty():
    df = pd.DataFrame(
        {
            "ticket_text": ["Battery drain", "Battery drain", "   ", None, "Charger fault"],
            "language": ["English", "English", "English", "English", "English"],
        }
    )
    out = preprocess_dataframe(df)
    assert len(out) == 2
    assert list(out["ticket_text"]) == ["Battery drain", "Charger fault"]


def test_leakage_free_splits_and_tfidf_shape():
    df = pd.read_csv(DATASET_PATH)
    splits = prepare_splits_and_features(df)

    total = len(splits.df_train) + len(splits.df_val) + len(splits.df_test)
    assert total == len(df)

    # Disjointness check (no ticket_id overlap across splits)
    train_ids = set(splits.df_train["ticket_id"])
    val_ids = set(splits.df_val["ticket_id"])
    test_ids = set(splits.df_test["ticket_id"])
    assert train_ids.isdisjoint(val_ids)
    assert train_ids.isdisjoint(test_ids)
    assert val_ids.isdisjoint(test_ids)

    # Feature matrix dimensions match across splits
    assert splits.X_train.shape[0] == len(splits.df_train)
    assert splits.X_val.shape[0] == len(splits.df_val)
    assert splits.X_test.shape[0] == len(splits.df_test)
    assert splits.X_train.shape[1] == splits.X_val.shape[1] == splits.X_test.shape[1]
    assert splits.X_train.shape[1] > 1000

    # Label encoders cover all targets
    assert set(splits.label_encoders.keys()) == {"category", "priority", "sentiment"}
    assert len(splits.label_encoders["category"].classes_) == 6
    assert len(splits.label_encoders["priority"].classes_) == 4
    assert len(splits.label_encoders["sentiment"].classes_) == 3
