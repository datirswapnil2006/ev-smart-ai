"""
Phase 3: Custom Machine Learning Model Training & Evaluation for EV Smart AI.

Trains and compares 4 algorithms:
- Logistic Regression
- Multinomial Naive Bayes
- Support Vector Machine (LinearSVC + CalibratedClassifierCV for probabilities)
- Random Forest

Targets:
- category
- priority
- sentiment

Selects the best model per target strictly using validation weighted F1-score,
evaluates on the held-out test set (including language-wise & category-wise
metrics), saves Joblib artifacts, and generates docs/model_evaluation_report.md.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

BACKEND_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = BACKEND_DIR.parent
sys.path.insert(0, str(BACKEND_DIR))

from app.ml.preprocessing import prepare_splits_and_features

DATASET_PATH = BACKEND_DIR / "data" / "processed" / "consolidated_dataset.csv"
SAVED_MODELS_DIR = BACKEND_DIR / "models"
MIRROR_MODELS_DIR = BACKEND_DIR / "saved_models"
DOCS_DIR = ROOT_DIR / "docs"
REPORT_PATH = DOCS_DIR / "model_evaluation_report.md"
METADATA_PATH = SAVED_MODELS_DIR / "model_metadata.json"

TARGETS = ("category", "priority", "sentiment")


def build_candidate_models(random_state: int = 42) -> Dict[str, Any]:
    """Instantiate the 4 candidate classifiers."""
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            C=2.0,
            class_weight="balanced",
            random_state=random_state,
        ),
        "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
        "Support Vector Machine": CalibratedClassifierCV(
            estimator=LinearSVC(
                C=1.0,
                class_weight="balanced",
                random_state=random_state,
            ),
            cv=3,
            method="sigmoid",
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=250,
            class_weight="balanced",
            random_state=random_state,
            n_jobs=-1,
        ),
    }


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
    return {
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "precision_weighted": round(float(precision_score(y_true, y_pred, average="weighted", zero_division=0)), 4),
        "recall_weighted": round(float(recall_score(y_true, y_pred, average="weighted", zero_division=0)), 4),
        "f1_weighted": round(float(f1_score(y_true, y_pred, average="weighted", zero_division=0)), 4),
        "f1_macro": round(float(f1_score(y_true, y_pred, average="macro", zero_division=0)), 4),
    }


def evaluate_language_wise(
    df_test: pd.DataFrame,
    y_true: np.ndarray,
    y_pred: np.ndarray,
) -> Dict[str, Dict[str, Any]]:
    lang_metrics: Dict[str, Dict[str, Any]] = {}
    for lang, idx in df_test.groupby("language").groups.items():
        idx_list = list(idx)
        yt = y_true[idx_list]
        yp = y_pred[idx_list]
        lang_metrics[str(lang)] = {
            "samples": len(idx_list),
            "accuracy": round(float(accuracy_score(yt, yp)), 4),
            "f1_weighted": round(float(f1_score(yt, yp, average="weighted", zero_division=0)), 4),
        }
    return dict(sorted(lang_metrics.items()))


def generate_markdown_report(metadata: Dict[str, Any]) -> str:
    lines: List[str] = [
        "# EV Smart AI – Model Evaluation Report (Phase 3)",
        "",
        f"**Generated At (UTC):** {metadata['trained_at_utc']}  ",
        f"**Dataset:** `backend/data/processed/consolidated_dataset.csv` ({metadata['dataset_rows']} records)  ",
        f"**Split Sizes:** Train = {metadata['split_sizes']['train']}, "
        f"Validation = {metadata['split_sizes']['val']}, "
        f"Test = {metadata['split_sizes']['test']}  ",
        f"**TF-IDF Feature Count:** {metadata['num_features']}",
        "",
        "> **Note:** All metrics below are observed directly from the validation and held-out test splits of the user-provided CSV datasets (`ev_app_support_tickets.csv` and `complaints.csv`).",
        "",
    ]

    for target in TARGETS:
        t_info = metadata["targets"][target]
        lines.extend(
            [
                f"## Target: `{target}`",
                "",
                f"**Selected Best Model (by Validation Weighted F1):** `{t_info['best_model']}`",
                "",
                "### Validation Set Model Comparison",
                "",
                "| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |",
                "|---|---:|---:|---:|---:|---:|",
            ]
        )
        for model_name, m in t_info["validation_comparison"].items():
            lines.append(
                f"| {model_name} | {m['accuracy']:.4f} | {m['precision_weighted']:.4f} | "
                f"{m['recall_weighted']:.4f} | {m['f1_weighted']:.4f} | {m['f1_macro']:.4f} |"
            )

        tm = t_info["test_metrics"]
        lines.extend(
            [
                "",
                "### Held-Out Test Set Performance (Selected Model)",
                "",
                f"- **Accuracy:** {tm['accuracy']:.4f}",
                f"- **Precision (Weighted):** {tm['precision_weighted']:.4f}",
                f"- **Recall (Weighted):** {tm['recall_weighted']:.4f}",
                f"- **F1-Score (Weighted):** {tm['f1_weighted']:.4f}",
                f"- **F1-Score (Macro):** {tm['f1_macro']:.4f}",
                "",
                "#### Classification Report (Test Set)",
                "",
                "```text",
                t_info["test_classification_report"].strip(),
                "```",
                "",
                "#### Language-Wise Test Performance",
                "",
                "| Language | Samples | Accuracy | F1 (Weighted) |",
                "|---|---:|---:|---:|",
            ]
        )
        for lang, lm in t_info["language_wise_test"].items():
            lines.append(
                f"| {lang} | {lm['samples']} | {lm['accuracy']:.4f} | {lm['f1_weighted']:.4f} |"
            )

        lines.append("")

    return "\n".join(lines)


def train_and_evaluate() -> Dict[str, Any]:
    df = pd.read_csv(DATASET_PATH)
    if "ticket_text" not in df.columns:
        df["ticket_text"] = (
            df["subject"].fillna("").astype(str).str.strip()
            + ". "
            + df["description"].fillna("").astype(str).str.strip()
        ).str.strip(". ")
    splits = prepare_splits_and_features(df)

    SAVED_MODELS_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    metadata: Dict[str, Any] = {
        "trained_at_utc": datetime.now(timezone.utc).isoformat(),
        "dataset_rows": len(df),
        "split_sizes": {
            "train": int(splits.X_train.shape[0]),
            "val": int(splits.X_val.shape[0]),
            "test": int(splits.X_test.shape[0]),
        },
        "num_features": int(splits.X_train.shape[1]),
        "targets": {},
    }

    for target in TARGETS:
        print(f"\n=== Training models for target: {target} ===")
        candidates = build_candidate_models()
        val_comparison: Dict[str, Dict[str, float]] = {}
        best_name = ""
        best_score = -1.0
        best_model = None

        y_tr = splits.y_train[target]
        y_va = splits.y_val[target]
        y_te = splits.y_test[target]
        le = splits.label_encoders[target]

        for name, model in candidates.items():
            model.fit(splits.X_train, y_tr)
            val_pred = model.predict(splits.X_val)
            metrics = compute_metrics(y_va, val_pred)
            val_comparison[name] = metrics
            print(
                f"  {name:26s} | Val Acc: {metrics['accuracy']:.4f} | "
                f"Val F1(W): {metrics['f1_weighted']:.4f}"
            )

            score = (metrics["f1_weighted"], metrics["accuracy"])
            best_tuple = (best_score, val_comparison[best_name]["accuracy"]) if best_name else (-1.0, -1.0)
            if score > best_tuple:
                best_score = metrics["f1_weighted"]
                best_name = name
                best_model = model

        test_pred = best_model.predict(splits.X_test)
        test_metrics = compute_metrics(y_te, test_pred)
        cls_report = classification_report(
            y_te,
            test_pred,
            target_names=list(le.classes_),
            zero_division=0,
        )
        cm = confusion_matrix(y_te, test_pred).tolist()
        lang_wise = evaluate_language_wise(splits.df_test, y_te, test_pred)

        print(f"  -> Selected: {best_name} | Test Acc: {test_metrics['accuracy']:.4f} | Test F1(W): {test_metrics['f1_weighted']:.4f}")

        model_path = SAVED_MODELS_DIR / f"{target}_model.joblib"
        joblib.dump(best_model, model_path)

        metadata["targets"][target] = {
            "best_model": best_name,
            "classes": list(le.classes_),
            "validation_comparison": val_comparison,
            "test_metrics": test_metrics,
            "test_classification_report": cls_report,
            "confusion_matrix": cm,
            "language_wise_test": lang_wise,
        }

    joblib.dump(splits.vectorizer, SAVED_MODELS_DIR / "vectorizer.joblib")
    joblib.dump(splits.label_encoders, SAVED_MODELS_DIR / "label_encoders.joblib")

    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    report_md = generate_markdown_report(metadata)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report_md)

    # Mirror to backend/saved_models for backward compatibility
    import shutil
    MIRROR_MODELS_DIR.mkdir(parents=True, exist_ok=True)
    for item in SAVED_MODELS_DIR.iterdir():
        if item.is_file():
            shutil.copy2(item, MIRROR_MODELS_DIR / item.name)

    print(f"\nSaved models and metadata to {SAVED_MODELS_DIR}")
    print(f"Saved evaluation report to {REPORT_PATH}")
    return metadata


if __name__ == "__main__":
    train_and_evaluate()
