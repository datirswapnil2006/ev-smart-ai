# EV Smart AI – Multilingual Evaluation Report (Phase 8)

## 1. Supported Languages (10)
1. English (`Latin`)
2. Hindi (`Devanagari`)
3. Marathi (`Devanagari`)
4. Bengali (`Bengali`)
5. Tamil (`Tamil`)
6. Telugu (`Telugu`)
7. Kannada (`Kannada`)
8. Malayalam (`Malayalam`)
9. Gujarati (`Gujarati`)
10. Punjabi (`Gurmukhi`)

## 2. Multilingual Architecture Summary

- **Native-Language Training Data:** `backend/datasets/ev_support_dataset.csv` includes 1,496 native-script examples across all 10 languages (360 English, 144 Hindi, 124 each for Marathi, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, Punjabi).
- **Language-Aware Preprocessing:** `backend/app/ml/preprocessing.py` preserves Unicode combining marks (`NFC`), Indic scripts (`\u0900-\u0D7F`), and EV technical terms, while combining word (1–2 gram) and character-boundary (3–5 gram) TF-IDF features.
- **Automatic Language Detection:** `backend/app/ml/language_config.py` identifies all 10 scripts and disambiguates Hindi vs. Marathi using Devanagari lexical markers, while rejecting unsupported scripts (`status="unsupported_language"`).
- **Translated Response Templates:** `backend/app/ml/response_templates.py` provides 60 category-specific localized templates (10 languages × 6 categories) plus localized `empty` and `low_confidence` fallback templates.
- **Original Message Preservation:** `messages.original_text` and `support_tickets.description` store the exact customer input unmodified.

## 3. Language-Wise Test Performance (Category Model: Logistic Regression)

| Language | Test Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 19 | 1.0000 | 1.0000 |
| English | 54 | 1.0000 | 1.0000 |
| Gujarati | 18 | 1.0000 | 1.0000 |
| Hindi | 22 | 0.8636 | 0.8413 |
| Kannada | 19 | 1.0000 | 1.0000 |
| Malayalam | 18 | 1.0000 | 1.0000 |
| Marathi | 19 | 1.0000 | 1.0000 |
| Punjabi | 18 | 1.0000 | 1.0000 |
| Tamil | 19 | 1.0000 | 1.0000 |
| Telugu | 18 | 1.0000 | 1.0000 |

> **Honesty Note:** These metrics reflect held-out test performance on the synthetic native-script dataset. Real-world multilingual accuracy on unseen user phrasing, typos, and code-switched text (e.g., Hinglish/Tanglish) will require real production training data.
