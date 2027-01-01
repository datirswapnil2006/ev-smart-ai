"""
Translate a balanced sample of English rows from backend/datasets/ev_training_dataset.csv
into the 9 supported Indian languages using rate-limit-safe batch translation.
"""

from __future__ import annotations

import time
from pathlib import Path
import pandas as pd
from deep_translator import GoogleTranslator

DATASET_PATH = Path(__file__).resolve().parents[1] / "datasets" / "ev_training_dataset.csv"

LANG_CODES = {
    "Hindi": "hi",
    "Marathi": "mr",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Gujarati": "gu",
    "Punjabi": "pa",
}


def translate_and_augment(samples_per_category: int = 8) -> None:
    df = pd.read_csv(DATASET_PATH)
    en_df = df[df["language"] == "English"].copy()

    concise_en = en_df[en_df["ticket_text"].str.len() <= 220].copy()
    sample_parts = []
    for _, grp in concise_en.groupby("category"):
        sample_parts.append(grp.sample(n=min(len(grp), samples_per_category), random_state=42))
    sample_df = pd.concat(sample_parts, ignore_index=True)

    texts = [str(t)[:220] for t in sample_df["ticket_text"].tolist()]
    records = sample_df.to_dict(orient="records")
    new_rows = []

    print(f"Batch-translating {len(texts)} English rows into 9 Indian languages...")
    for lang_name, lang_code in LANG_CODES.items():
        try:
            translator = GoogleTranslator(source="en", target=lang_code)
            translated_list = []
            for i in range(0, len(texts), 24):
                batch = texts[i : i + 24]
                translated_list.extend(translator.translate_batch(batch))
                time.sleep(0.8)

            for rec, tr in zip(records, translated_list):
                if tr and str(tr).strip():
                    new_rows.append(
                        {
                            "ticket_text": str(tr).strip(),
                            "category": rec["category"],
                            "priority": rec["priority"],
                            "sentiment": rec["sentiment"],
                            "language": lang_name,
                        }
                    )
            print(f"  {lang_name}: {len(translated_list)} rows translated")
        except Exception as exc:
            print(f"  {lang_name}: skipped ({exc.__class__.__name__})")
        time.sleep(1.2)

    if not new_rows:
        print("No translated rows were produced.")
        return

    aug_df = pd.DataFrame(new_rows)
    combined = pd.concat(
        [en_df[["ticket_text", "category", "priority", "sentiment", "language"]], aug_df],
        ignore_index=True,
    )
    combined = combined.dropna(subset=["ticket_text", "category", "priority", "sentiment", "language"])
    combined = combined.drop_duplicates(subset=["ticket_text"]).reset_index(drop=True)
    combined.insert(0, "ticket_id", [f"TKT-{i:05d}" for i in range(1, len(combined) + 1)])

    combined.to_csv(DATASET_PATH, index=False, encoding="utf-8-sig")
    print(f"Updated {DATASET_PATH} with {len(combined)} total records.")
    print("\nLanguage counts:\n", combined["language"].value_counts())


if __name__ == "__main__":
    translate_and_augment()
