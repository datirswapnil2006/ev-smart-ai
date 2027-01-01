"""
Phase 1 & 2: Inspect, standardise, and consolidate compatible EV customer support
CSV datasets into backend/data/processed/consolidated_dataset.csv.

Preserves all original CSV files untouched.
Schema:
ticket_id, category, subject, description, priority, sentiment, language, source_type
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
BACKEND_DIR = ROOT_DIR / "backend"
PROCESSED_DIR = BACKEND_DIR / "data" / "processed"
OUT_CSV = PROCESSED_DIR / "consolidated_dataset.csv"
REVIEW_CSV = PROCESSED_DIR / "review_invalid_records.csv"
QUALITY_REPORT = ROOT_DIR / "docs" / "consolidated_dataset_quality_report.md"

TARGET_CATEGORIES = {
    "Charging",
    "Payment or refund",
    "Account",
    "App problem",
    "Something else",
}

CATEGORY_MAP = {
    # Provided 5 categories
    "Charging": "Charging",
    "Payment or refund": "Payment or refund",
    "Account": "Account",
    "App problem": "App problem",
    "Something else": "Something else",
    # From EV_Smart_AI_English_Customer_Query_Dataset.csv
    "Charging Problems": "Charging",
    "Accessories and Home Charger": "Charging",
    "Payment and Billing": "Payment or refund",
    "Account and Customer Support": "Account",
    "Mobile App and Software": "App problem",
    "Vehicle Connectivity and Navigation": "App problem",
    "Battery and Range": "Something else",
    "Vehicle Performance and Driving": "Something else",
    "Service and Maintenance": "Something else",
    "Warranty and Insurance": "Something else",
    "Delivery and Vehicle Documentation": "Something else",
    "Safety and Emergency": "Something else",
    # From backend/datasets/ev_training_dataset.csv
    "Charging Issues": "Charging",
    "Software and Application Issues": "App problem",
    "Battery Issues": "Something else",
    "Vehicle Performance": "Something else",
}

SENTIMENT_MAP = {
    "Negative": "Negative",
    "Frustrated": "Negative",
    "Disappointed": "Negative",
    "Concerned": "Negative",
    "Confused": "Neutral",
    "Neutral": "Neutral",
    "Positive": "Positive",
}

ALLOWED_PRIORITIES = {"Low", "Medium", "High", "Critical"}


def _split_subject_desc(text: str) -> tuple[str, str]:
    s = str(text).strip()
    if "." in s:
        first, rest = s.split(".", 1)
        subj = first.strip()[:100]
        desc = s[:1000]
        return (subj if len(subj) >= 3 else s[:100]), desc
    return s[:100], s[:1000]


def consolidate() -> dict:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    frames = []
    stats = {"sources": {}, "duplicates_removed": 0, "conflicts_flagged": 0, "invalid_records": 0}

    # 1. Provided CSV: ev_smart_ai_support_ticket_training_dataset.csv
    p1 = ROOT_DIR / "ev_smart_ai_support_ticket_training_dataset.csv"
    if p1.exists():
        df1 = pd.read_csv(p1)
        stats["sources"][p1.name] = len(df1)
        df1_std = pd.DataFrame(
            {
                "ticket_id": df1["ticket_id"].astype(str),
                "category": df1["category"].map(lambda c: CATEGORY_MAP.get(str(c).strip())),
                "subject": df1["subject"].astype(str).str.strip().str.slice(0, 100),
                "description": df1["description"].astype(str).str.strip().str.slice(0, 1000),
                "priority": df1["priority"].astype(str).str.strip(),
                "sentiment": df1["sentiment"].map(lambda s: SENTIMENT_MAP.get(str(s).strip())),
                "language": df1["language"].astype(str).str.strip(),
                "source_type": df1["source_type"].astype(str).str.strip(),
            }
        )
        frames.append(df1_std)

    # 2. Existing CSV: EV_Smart_AI_English_Customer_Query_Dataset.csv
    p2 = ROOT_DIR / "EV_Smart_AI_English_Customer_Query_Dataset.csv"
    if p2.exists():
        df2 = pd.read_csv(p2)
        stats["sources"][p2.name] = len(df2)
        pairs = [_split_subject_desc(t) for t in df2["ticket_text"].fillna("")]
        df2_std = pd.DataFrame(
            {
                "ticket_id": df2["ticket_id"].astype(str),
                "category": df2["category"].map(lambda c: CATEGORY_MAP.get(str(c).strip())),
                "subject": [p[0] for p in pairs],
                "description": [p[1] for p in pairs],
                "priority": df2["priority"].astype(str).str.strip(),
                "sentiment": df2["sentiment"].map(lambda s: SENTIMENT_MAP.get(str(s).strip())),
                "language": df2["language"].astype(str).str.strip(),
                "source_type": df2["data_source"].astype(str).str.strip(),
            }
        )
        frames.append(df2_std)

    # 3. Existing CSV: backend/datasets/ev_training_dataset.csv
    p3 = BACKEND_DIR / "datasets" / "ev_training_dataset.csv"
    if p3.exists():
        df3 = pd.read_csv(p3)
        stats["sources"]["backend/datasets/ev_training_dataset.csv"] = len(df3)
        pairs = [_split_subject_desc(t) for t in df3["ticket_text"].fillna("")]
        df3_std = pd.DataFrame(
            {
                "ticket_id": df3["ticket_id"].astype(str),
                "category": df3["category"].map(lambda c: CATEGORY_MAP.get(str(c).strip())),
                "subject": [p[0] for p in pairs],
                "description": [p[1] for p in pairs],
                "priority": df3["priority"].astype(str).str.strip(),
                "sentiment": df3["sentiment"].map(lambda s: SENTIMENT_MAP.get(str(s).strip())),
                "language": df3["language"].astype(str).str.strip(),
                "source_type": df3["language"].map(lambda l: "real_complaint_or_ticket" if l == "English" else "synthetic_multilingual"),
            }
        )
        frames.append(df3_std)

    merged = pd.concat(frames, ignore_index=True)

    # Validate records (never invent missing labels)
    invalid_mask = (
        merged["category"].isna()
        | ~merged["category"].isin(TARGET_CATEGORIES)
        | ~merged["priority"].isin(ALLOWED_PRIORITIES)
        | merged["sentiment"].isna()
        | (merged["subject"].str.len() < 2)
        | (merged["description"].str.len() < 5)
    )
    invalid_df = merged[invalid_mask].copy()
    valid_df = merged[~invalid_mask].copy()
    stats["invalid_records"] = len(invalid_df)
    invalid_df.to_csv(REVIEW_CSV, index=False, encoding="utf-8-sig")

    # Identify conflicting labels on identical normalized descriptions
    valid_df["_norm_key"] = valid_df["description"].str.lower().str.strip()
    cat_counts = valid_df.groupby("_norm_key")["category"].nunique()
    conflicting_keys = set(cat_counts[cat_counts > 1].index)
    stats["conflicts_flagged"] = len(conflicting_keys)

    # Remove exact duplicates (keeping first occurrence, prioritizing provided dataset first)
    before_dedup = len(valid_df)
    valid_df = valid_df.drop_duplicates(subset=["_norm_key"]).drop(columns=["_norm_key"]).reset_index(drop=True)
    stats["duplicates_removed"] = before_dedup - len(valid_df)

    valid_df["ticket_id"] = [f"CON-{i:05d}" for i in range(1, len(valid_df) + 1)]
    valid_df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
    stats["final_records"] = len(valid_df)

    # Write quality report
    report_lines = [
        "# Consolidated EV Support Dataset – Quality Report",
        "",
        f"**Output File:** `backend/data/processed/consolidated_dataset.csv` ({len(valid_df)} records)",
        f"**Review File (Invalid/Incomplete):** `backend/data/processed/review_invalid_records.csv` ({len(invalid_df)} records)",
        "",
        "## Source Files Discovered & Merged",
        "",
        "| Source Dataset | Raw Rows |",
        "|---|---:|",
    ]
    for name, cnt in stats["sources"].items():
        report_lines.append(f"| `{name}` | {cnt} |")

    report_lines.extend(
        [
            "",
            "## Deduplication & Validation Summary",
            f"- **Exact Duplicates Removed:** {stats['duplicates_removed']}",
            f"- **Conflicting Label Groups Detected:** {stats['conflicts_flagged']}",
            f"- **Invalid / Incomplete Records Isolated:** {stats['invalid_records']}",
            f"- **Final Consolidated Records:** {stats['final_records']}",
            "",
            "## Category Distribution",
            "",
        ]
    )
    for cat, cnt in valid_df["category"].value_counts().items():
        report_lines.append(f"- `{cat}`: {cnt}")

    report_lines.extend(["", "## Priority Distribution", ""])
    for pri, cnt in valid_df["priority"].value_counts().items():
        report_lines.append(f"- `{pri}`: {cnt}")

    report_lines.extend(["", "## Sentiment Distribution", ""])
    for sen, cnt in valid_df["sentiment"].value_counts().items():
        report_lines.append(f"- `{sen}`: {cnt}")

    QUALITY_REPORT.write_text("\n".join(report_lines), encoding="utf-8")
    print(f"Consolidated {len(valid_df)} records -> {OUT_CSV}")
    print(f"Duplicates removed: {stats['duplicates_removed']}, Invalid: {stats['invalid_records']}, Conflicts: {stats['conflicts_flagged']}")
    print("\nCategory counts:\n", valid_df["category"].value_counts())
    return stats


if __name__ == "__main__":
    consolidate()
