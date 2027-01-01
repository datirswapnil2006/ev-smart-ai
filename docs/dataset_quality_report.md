# EV Support Dataset – Quality Report (Phase 1)

**Dataset File:** `backend/datasets/ev_support_dataset.csv`  
**Total Records:** 1,496  
**Validation Status:** PASSED (`pytest backend/tests/test_dataset.py` — 4/4 tests passed)

## 1. Data Provenance Notice

This dataset consists of **synthetically generated, domain-realistic EV customer support tickets** produced deterministically (`SEED = 42`) by `backend/training/generate_dataset.py`. It is **not** real production customer data. Real, verified customer support tickets should be collected and evaluated separately before claiming real-world production generalization.

## 2. Integrity Checks

| Check | Result |
|---|---|
| Missing values (`ticket_id`, `ticket_text`, `category`, `priority`, `sentiment`, `language`) | 0 nulls across all 6 columns |
| Duplicate `ticket_id` | 0 duplicates |
| Duplicate `ticket_text` | 0 duplicates (1,496 unique messages) |
| Empty or whitespace-only `ticket_text` | 0 records |
| Character length (`min` / `mean` / `max`) | 39 / 76.79 / 110 characters |
| Word count (`min` / `mean` / `max`) | 5 / 12.34 / 22 words |

## 3. Class & Language Distribution

### Category Distribution (Balanced)
- `Charging Issues`: 276
- `Battery Issues`: 244
- `Payment and Billing`: 244
- `Software and Application Issues`: 244
- `Vehicle Performance`: 244
- `Service and Maintenance`: 244

### Priority Distribution
- `Low`: 580
- `High`: 406
- `Critical`: 274
- `Medium`: 236

### Sentiment Distribution
- `Negative`: 868
- `Neutral`: 340
- `Positive`: 288

### Language Distribution (All 10 Supported Languages)
- `English`: 360
- `Hindi`: 144
- `Bengali`, `Gujarati`, `Kannada`, `Malayalam`, `Marathi`, `Punjabi`, `Tamil`, `Telugu`: 124 each

### Cross-Coverage (`category × language`)
- Every `(category, language)` pair has between **20** (minimum) and **60** (maximum) unique samples, ensuring zero empty cells for stratified train/validation/test splitting in Phase 2.

## 4. Known Limitations & Recommendations

1. **Synthetic phrasing:** Templates + contextual frames provide clean, structured multilingual examples, but real user messages will contain typos, code-switching (e.g., Hinglish/Tanglish), and informal abbreviations.
2. **Sentiment imbalance:** `Negative` (868) is larger than `Neutral` (340) and `Positive` (288), which reflects real support queues; `class_weight="balanced"` or stratified sampling should be evaluated in Phase 3.
