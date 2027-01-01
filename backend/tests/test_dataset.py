"""Validation tests for Phase 1 dataset quality and integrity."""

from pathlib import Path
import pandas as pd

DATASET_PATH = Path(__file__).resolve().parents[1] / "datasets" / "ev_training_dataset.csv"

EXPECTED_COLUMNS = [
    "ticket_id",
    "ticket_text",
    "category",
    "priority",
    "sentiment",
    "language",
]

EXPECTED_CATEGORIES = {
    "Battery Issues",
    "Charging Issues",
    "Payment and Billing",
    "Software and Application Issues",
    "Vehicle Performance",
    "Service and Maintenance",
}

EXPECTED_PRIORITIES = {"Low", "Medium", "High", "Critical"}
EXPECTED_SENTIMENTS = {"Positive", "Neutral", "Negative"}
EXPECTED_LANGUAGES = {
    "English",
    "Hindi",
    "Marathi",
    "Bengali",
    "Tamil",
    "Telugu",
    "Kannada",
    "Malayalam",
    "Gujarati",
    "Punjabi",
    "Turkish",
    "Persian",
}


def test_dataset_exists_and_schema():
    assert DATASET_PATH.exists(), f"Dataset not found at {DATASET_PATH}"
    df = pd.read_csv(DATASET_PATH)
    assert list(df.columns) == EXPECTED_COLUMNS
    assert len(df) >= 1000, "Dataset should have at least 1,000 records"


def test_no_missing_or_duplicate_values():
    df = pd.read_csv(DATASET_PATH)
    assert df.isnull().sum().sum() == 0, "Dataset contains missing values"
    assert df["ticket_id"].is_unique, "Duplicate ticket_id found"
    assert df["ticket_text"].is_unique, "Duplicate ticket_text found"
    assert (df["ticket_text"].str.strip().str.len() > 0).all(), "Empty ticket_text found"


def test_valid_labels_and_full_coverage():
    df = pd.read_csv(DATASET_PATH)
    assert set(df["category"].unique()) == EXPECTED_CATEGORIES
    assert set(df["priority"].unique()) == EXPECTED_PRIORITIES
    assert set(df["sentiment"].unique()) == EXPECTED_SENTIMENTS
    assert set(df["language"].unique()).issubset(EXPECTED_LANGUAGES)


def test_category_coverage():
    df = pd.read_csv(DATASET_PATH)
    assert (df["category"].value_counts() >= 100).all(), "Every category should have >= 100 real samples"
