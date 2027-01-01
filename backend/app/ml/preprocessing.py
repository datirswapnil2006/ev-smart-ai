"""
Language-aware NLP preprocessing, TF-IDF feature extraction, label encoding,
and leakage-free train/validation/test splitting for EV Smart AI.

Preserves:
- All 10 supported scripts (Latin + Devanagari, Bengali, Tamil, Telugu,
  Kannada, Malayalam, Gujarati, Gurmukhi) including Unicode combining marks.
- Meaningful EV terminology, error codes (e.g., P0A80), percentages (80%),
  and technical abbreviations (BMS, SOC, CCS2, OTA, MCB, DC, AC, UPI, GST).
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import FeatureUnion
from sklearn.preprocessing import LabelEncoder

# Lightweight, domain-safe English stopwords (negations like "not", "no", "never",
# "cannot" are intentionally EXCLUDED so negative/fault signals are preserved).
ENGLISH_STOPWORDS = frozenset(
    {
        "a", "an", "the", "is", "am", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "shall", "should",
        "can", "could", "may", "might", "must", "i", "me", "my", "we", "our", "you",
        "your", "he", "she", "it", "its", "they", "their", "this", "that", "these",
        "those", "of", "in", "on", "at", "to", "for", "with", "by", "from", "as",
        "into", "about", "and", "or", "if", "then", "so", "hi", "hello", "please",
    }
)

# Protected EV domain tokens that should never be stripped or mangled
EV_PROTECTED_TOKENS = frozenset(
    {
        "ev", "bms", "soc", "soh", "ota", "ccs2", "mcb", "ac", "dc", "upi", "gst",
        "kwh", "kw", "km", "kmh", "obd", "abs", "esp", "regen", "limp", "p0a80",
    }
)

# Keep word characters across all Unicode scripts, combining marks,
# Indic (\u0900-\u0d7f) and Persian/Arabic (\u0600-\u06ff) characters, digits, %, and whitespace.
_PUNCT_RE = re.compile(r"[^\w\s%\u0600-\u06FF\u0750-\u077F\u0900-\u0D7F]", flags=re.UNICODE)
_MULTI_SPACE_RE = re.compile(r"\s+")
_TOKEN_RE = re.compile(r"[\w%\u0600-\u06FF\u0750-\u077F\u0900-\u0D7F]+", flags=re.UNICODE)

# Persian/Arabic character normalization map
_PERSIAN_CHAR_MAP = str.maketrans(
    {
        "\u064a": "\u06cc",  # Arabic Yeh (ي) -> Persian Yeh (ی)
        "\u0649": "\u06cc",  # Alef Maksura (ى) -> Persian Yeh (ی)
        "\u0643": "\u06a9",  # Arabic Kaf (ك) -> Persian Kaf (ک)
        "\u0629": "\u0647",  # Teh Marbuta (ة) -> Heh (ه)
        "\u0623": "\u0627",  # Alef with Hamza above -> Alef
        "\u0625": "\u0627",  # Alef with Hamza below -> Alef
        "\u0622": "\u0627",  # Alef with Madda -> Alef
        "\u0624": "\u0648",  # Waw with Hamza -> Waw
        "\u0626": "\u06cc",  # Yeh with Hamza -> Persian Yeh
        "\u200c": " ",       # Zero-width non-joiner (ZWNJ) -> space for consistent tokenization
        "\u060c": " ",       # Arabic/Persian comma (،)
        "\u061b": " ",       # Arabic/Persian semicolon (؛)
        "\u061f": " ",       # Arabic/Persian question mark (؟)
        # Persian & Arabic-Indic digits -> ASCII digits
        "۰": "0", "۱": "1", "۲": "2", "۳": "3", "۴": "4",
        "۵": "5", "۶": "6", "۷": "7", "۸": "8", "۹": "9",
        "٠": "0", "١": "1", "٢": "2", "٣": "3", "٤": "4",
        "٥": "5", "٦": "6", "٧": "7", "٨": "8", "٩": "9",
    }
)
_ARABIC_DIACRITICS_RE = re.compile(r"[\u064B-\u065F\u0670\u06D6-\u06ED]")


def normalize_persian_arabic(text: str) -> str:
    """Normalize Arabic/Persian character variants, diacritics, digits, and ZWNJ."""
    text = _ARABIC_DIACRITICS_RE.sub("", text)
    return text.translate(_PERSIAN_CHAR_MAP)


def clean_text(
    text: str,
    language: Optional[str] = None,
    remove_english_stopwords: bool = True,
) -> str:
    """
    Normalize and clean a customer support message while preserving Indic/Persian
    scripts, EV abbreviations, percentages, and negation words.
    """
    if not isinstance(text, str):
        return ""

    # NFC normalization ensures consistent Unicode representation for Indic/Persian scripts
    normalized = unicodedata.normalize("NFC", text).strip()
    if not normalized:
        return ""

    # Normalize Arabic/Persian variants (ي->ی, ك->ک, ZWNJ, Persian punctuation/digits)
    normalized = normalize_persian_arabic(normalized)

    # Lowercasing affects Latin characters safely without altering Indic/Persian scripts
    normalized = normalized.lower()

    # Replace punctuation (keeping % and Indic/alphanumeric characters) with space
    cleaned = _PUNCT_RE.sub(" ", normalized)
    cleaned = _MULTI_SPACE_RE.sub(" ", cleaned).strip()

    if remove_english_stopwords and (language is None or language == "English"):
        tokens = _TOKEN_RE.findall(cleaned)
        filtered = [
            tok
            for tok in tokens
            if tok in EV_PROTECTED_TOKENS or tok not in ENGLISH_STOPWORDS
        ]
        # Fallback to original cleaned tokens if everything was filtered
        if filtered:
            return " ".join(filtered)

    return cleaned


def tokenize_text(text: str, language: Optional[str] = None) -> List[str]:
    """Tokenize normalized text into word tokens."""
    cleaned = clean_text(text, language=language)
    return _TOKEN_RE.findall(cleaned)


def preprocess_dataframe(
    df: pd.DataFrame,
    text_col: str = "ticket_text",
    lang_col: str = "language",
    drop_duplicates: bool = True,
) -> pd.DataFrame:
    """
    Clean text, drop missing/empty rows, and remove duplicate messages.
    """
    out = df.copy()
    out = out.dropna(subset=[text_col]).copy()
    out[text_col] = out[text_col].astype(str).str.strip()
    out = out[out[text_col].str.len() > 0].copy()

    if drop_duplicates:
        out = out.drop_duplicates(subset=[text_col]).copy()

    languages = out[lang_col].tolist() if lang_col in out.columns else [None] * len(out)
    out["cleaned_text"] = [
        clean_text(txt, language=lang)
        for txt, lang in zip(out[text_col].tolist(), languages)
    ]
    out = out[out["cleaned_text"].str.len() > 0].reset_index(drop=True)
    return out


def build_tfidf_feature_union(
    max_word_features: int = 15000,
    max_char_features: int = 25000,
) -> FeatureUnion:
    """
    Build a combined word (1-2 gram) + character-boundary (3-5 gram) TF-IDF
    feature extractor suitable for English + 9 Indic scripts.
    """
    word_tfidf = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        token_pattern=r"(?u)[\w%\u0600-\u06FF\u0900-\u0D7F]+",
        min_df=2,
        max_features=max_word_features,
        sublinear_tf=True,
    )
    char_tfidf = TfidfVectorizer(
        analyzer="char_wb",
        ngram_range=(3, 5),
        min_df=3,
        max_features=max_char_features,
        sublinear_tf=True,
    )
    return FeatureUnion(
        transformer_list=[
            ("word_tfidf", word_tfidf),
            ("char_tfidf", char_tfidf),
        ]
    )


@dataclass
class SplitData:
    """Container for leakage-free train/validation/test splits and fitted transformers."""

    X_train: csr_matrix
    X_val: csr_matrix
    X_test: csr_matrix
    df_train: pd.DataFrame
    df_val: pd.DataFrame
    df_test: pd.DataFrame
    y_train: Dict[str, np.ndarray]
    y_val: Dict[str, np.ndarray]
    y_test: Dict[str, np.ndarray]
    vectorizer: FeatureUnion
    label_encoders: Dict[str, LabelEncoder]


def prepare_splits_and_features(
    df: pd.DataFrame,
    target_cols: Iterable[str] = ("category", "priority", "sentiment"),
    test_size: float = 0.15,
    val_size: float = 0.15,
    random_state: int = 42,
) -> SplitData:
    """
    Perform stratified train/val/test splitting BEFORE fitting TF-IDF and
    LabelEncoders to strictly prevent data leakage.
    """
    processed = preprocess_dataframe(df)

    # Stratify by category + language when every stratum has >= 3 samples; otherwise by category
    if "category" in processed.columns and "language" in processed.columns:
        candidate_key = processed["category"].astype(str) + "__" + processed["language"].astype(str)
        if candidate_key.value_counts().min() >= 3:
            strat_key = candidate_key
        else:
            strat_key = processed["category"].astype(str)
    elif "category" in processed.columns:
        strat_key = processed["category"].astype(str)
    else:
        strat_key = None

    df_train_val, df_test = train_test_split(
        processed,
        test_size=test_size,
        random_state=random_state,
        stratify=strat_key,
    )

    relative_val_size = val_size / (1.0 - test_size)
    if strat_key is not None:
        if "language" in df_train_val.columns:
            tv_key = df_train_val["category"].astype(str) + "__" + df_train_val["language"].astype(str)
            strat_train_val = tv_key if tv_key.value_counts().min() >= 2 else df_train_val["category"].astype(str)
        else:
            strat_train_val = df_train_val["category"].astype(str)
    else:
        strat_train_val = None

    df_train, df_val = train_test_split(
        df_train_val,
        test_size=relative_val_size,
        random_state=random_state,
        stratify=strat_train_val,
    )

    df_train = df_train.reset_index(drop=True)
    df_val = df_val.reset_index(drop=True)
    df_test = df_test.reset_index(drop=True)

    # Fit vectorizer ONLY on training text
    vectorizer = build_tfidf_feature_union()
    X_train = vectorizer.fit_transform(df_train["cleaned_text"])
    X_val = vectorizer.transform(df_val["cleaned_text"])
    X_test = vectorizer.transform(df_test["cleaned_text"])

    # Fit LabelEncoders ONLY on training labels
    label_encoders: Dict[str, LabelEncoder] = {}
    y_train: Dict[str, np.ndarray] = {}
    y_val: Dict[str, np.ndarray] = {}
    y_test: Dict[str, np.ndarray] = {}

    for col in target_cols:
        le = LabelEncoder()
        y_train[col] = le.fit_transform(df_train[col].astype(str))
        y_val[col] = le.transform(df_val[col].astype(str))
        y_test[col] = le.transform(df_test[col].astype(str))
        label_encoders[col] = le

    return SplitData(
        X_train=X_train,
        X_val=X_val,
        X_test=X_test,
        df_train=df_train,
        df_val=df_val,
        df_test=df_test,
        y_train=y_train,
        y_val=y_val,
        y_test=y_test,
        vectorizer=vectorizer,
        label_encoders=label_encoders,
    )
