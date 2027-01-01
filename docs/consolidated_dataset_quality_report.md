# Consolidated EV Support Dataset – Quality Report

**Output File:** `backend/data/processed/consolidated_dataset.csv` (8654 records)
**Review File (Invalid/Incomplete):** `backend/data/processed/review_invalid_records.csv` (0 records)

## Source Files Discovered & Merged

| Source Dataset | Raw Rows |
|---|---:|
| `ev_smart_ai_support_ticket_training_dataset.csv` | 115 |
| `EV_Smart_AI_English_Customer_Query_Dataset.csv` | 180 |
| `backend/datasets/ev_training_dataset.csv` | 8360 |

## Deduplication & Validation Summary
- **Exact Duplicates Removed:** 1
- **Conflicting Label Groups Detected:** 0
- **Invalid / Incomplete Records Isolated:** 0
- **Final Consolidated Records:** 8654

## Category Distribution

- `Something else`: 4168
- `App problem`: 1546
- `Charging`: 1466
- `Payment or refund`: 1436
- `Account`: 38

## Priority Distribution

- `Medium`: 4034
- `High`: 3516
- `Critical`: 593
- `Low`: 511

## Sentiment Distribution

- `Negative`: 7977
- `Neutral`: 404
- `Positive`: 273