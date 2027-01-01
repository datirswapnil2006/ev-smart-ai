"""
Prepare the training dataset exclusively from the user-provided CSV files:
1. ev_app_support_tickets.csv
2. complaints.csv (filtered for EV / battery / charging / software / vehicle performance / service complaints)

Outputs: backend/datasets/ev_training_dataset.csv
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
BACKEND_DIR = ROOT_DIR / "backend"
OUT_PATH = BACKEND_DIR / "datasets" / "ev_training_dataset.csv"

APP_TICKETS_PATH = ROOT_DIR / "ev_app_support_tickets.csv"
COMPLAINTS_PATH = ROOT_DIR / "complaints.csv"

APP_CATEGORY_MAP = {
    "Battery & Range": "Battery Issues",
    "Charging Session": "Charging Issues",
    "Charging Station Locator": "Charging Issues",
    "Payments & Billing": "Payment and Billing",
    "Login & Account": "Software and Application Issues",
    "Software & Service": "Software and Application Issues",
    "Notifications": "Software and Application Issues",
    "Vehicle Pairing": "Software and Application Issues",
    "Remote Controls": "Software and Application Issues",
    "Navigation & Trips": "Software and Application Issues",
    "App Performance": "Software and Application Issues",
    "UI & Accessibility": "Software and Application Issues",
}


def _map_app_sentiment(rating) -> str:
    if pd.isna(rating):
        return "Neutral"
    val = float(rating)
    if val >= 4.0:
        return "Positive"
    if val <= 2.0:
        return "Negative"
    return "Neutral"


def _map_complaint_category(comp: str, summary: str) -> str:
    s = f"{comp} {summary}".lower()
    if any(k in s for k in ("charg", "charger", "wallbox", "evse", "ccs", "j1772", "plug in", "supercharg")):
        return "Charging Issues"
    if any(k in s for k in ("battery", "bms", "cell", "12v", "high voltage", "thermal", "overheat", "range")):
        return "Battery Issues"
    if any(k in s for k in ("billing", "payment", "refund", "invoice", "subscription", "fee", "charge card")):
        return "Payment and Billing"
    if any(k in s for k in ("software", "infotainment", "ota", "app ", "screen", "bluetooth", "navigation", "update", "firmware")):
        return "Software and Application Issues"
    if any(k in s for k in ("dealer", "service center", "warranty", "recall", "repair", "technician", "appointment", "maintenance")):
        return "Service and Maintenance"
    return "Vehicle Performance"


def _map_complaint_priority(row) -> str:
    if bool(row.get("fire")) or bool(row.get("crash")) or (row.get("numberOfInjuries", 0) or 0) > 0 or (row.get("numberOfDeaths", 0) or 0) > 0:
        return "Critical"
    s = str(row.get("summary", "")).lower()
    if any(k in s for k in ("stall", "limp", "lost power", "brake", "steering", "smoke", "fire", "shut off", "died")):
        return "High"
    return "Medium"


def prepare_dataset(max_complaints_per_category: int = 1200) -> pd.DataFrame:
    frames = []

    # 1. Load ev_app_support_tickets.csv
    if APP_TICKETS_PATH.exists():
        app_df = pd.read_csv(APP_TICKETS_PATH)
        app_clean = pd.DataFrame(
            {
                "ticket_text": (
                    app_df["issue_title"].fillna("").astype(str).str.strip()
                    + ". "
                    + app_df["description"].fillna("").astype(str).str.strip()
                ).str.strip(". "),
                "category": app_df["category"].map(lambda c: APP_CATEGORY_MAP.get(c, "Software and Application Issues")),
                "priority": app_df["priority"].fillna("Medium"),
                "sentiment": app_df["satisfaction_rating"].map(_map_app_sentiment),
                "language": "English",
            }
        )
        frames.append(app_clean)

    # 2. Load complaints.csv (EV & component relevant rows)
    if COMPLAINTS_PATH.exists():
        comp_df = pd.read_csv(
            COMPLAINTS_PATH,
            usecols=["crash", "fire", "numberOfInjuries", "numberOfDeaths", "components", "summary"],
            low_memory=False,
        )
        comp_df = comp_df.dropna(subset=["summary"]).copy()
        summary_lower = comp_df["summary"].astype(str).str.lower()
        ev_mask = summary_lower.str.contains(
            r"electric vehicle|\bev\b|charging|charger|battery|hybrid|bms|software|infotainment|limp mode|regen|warranty|recall|dealer",
            regex=True,
        )
        comp_ev = comp_df[ev_mask].copy()
        comp_ev["category"] = [
            _map_complaint_category(c, s)
            for c, s in zip(comp_ev["components"].fillna(""), comp_ev["summary"])
        ]
        comp_ev["priority"] = comp_ev.apply(_map_complaint_priority, axis=1)
        comp_ev["sentiment"] = "Negative"
        comp_ev["language"] = "English"
        comp_ev["ticket_text"] = comp_ev["summary"].astype(str).str.strip().str.slice(0, 600)

        # Sample up to max_complaints_per_category per category to keep classes balanced and training fast
        sampled_parts = []
        for _, grp in comp_ev[["ticket_text", "category", "priority", "sentiment", "language"]].groupby("category"):
            sampled_parts.append(grp.sample(n=min(len(grp), max_complaints_per_category), random_state=42))
        if sampled_parts:
            frames.append(pd.concat(sampled_parts, ignore_index=True))

    if not frames:
        raise FileNotFoundError("No provided CSV datasets found in workspace root.")

    combined = pd.concat(frames, ignore_index=True)
    combined = combined.dropna(subset=["ticket_text", "category", "priority", "sentiment", "language"])
    combined["ticket_text"] = combined["ticket_text"].astype(str).str.strip()
    combined = combined[combined["ticket_text"].str.len() >= 10]
    combined = combined.drop_duplicates(subset=["ticket_text"]).reset_index(drop=True)
    combined.insert(0, "ticket_id", [f"TKT-{i:05d}" for i in range(1, len(combined) + 1)])

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    combined.to_csv(OUT_PATH, index=False, encoding="utf-8-sig")
    print(f"Saved {len(combined)} real records to {OUT_PATH}")
    print("\nCategory counts:\n", combined["category"].value_counts())
    print("\nPriority counts:\n", combined["priority"].value_counts())
    print("\nSentiment counts:\n", combined["sentiment"].value_counts())
    return combined


if __name__ == "__main__":
    prepare_dataset()
