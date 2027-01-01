# EV Smart AI – Model Evaluation Report (Phase 3)

**Generated At (UTC):** 2027-01-01T13:31:39.232185+00:00  
**Dataset:** `backend/data/processed/consolidated_dataset.csv` (8654 records)  
**Split Sizes:** Train = 6057, Validation = 1298, Test = 1299  
**TF-IDF Feature Count:** 40000

> **Note:** All metrics below are observed directly from the validation and held-out test splits of the user-provided CSV datasets (`ev_app_support_tickets.csv` and `complaints.csv`).

## Target: `category`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7743 | 0.7840 | 0.7743 | 0.7768 | 0.7319 |
| Multinomial Naive Bayes | 0.6418 | 0.6671 | 0.6418 | 0.6181 | 0.4738 |
| Support Vector Machine | 0.7997 | 0.8040 | 0.7997 | 0.7956 | 0.7748 |
| Random Forest | 0.8336 | 0.8491 | 0.8336 | 0.8277 | 0.7785 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.8337
- **Precision (Weighted):** 0.8491
- **Recall (Weighted):** 0.8337
- **F1-Score (Weighted):** 0.8264
- **F1-Score (Macro):** 0.7781

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

          Account       1.00      0.50      0.67         6
      App problem       0.87      0.78      0.82       230
         Charging       0.95      0.77      0.85       220
Payment or refund       0.90      0.54      0.68       215
   Something else       0.78      0.98      0.87       628

         accuracy                           0.83      1299
        macro avg       0.90      0.71      0.78      1299
     weighted avg       0.85      0.83      0.83      1299
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 13 | 1.0000 | 1.0000 |
| English | 1138 | 0.8199 | 0.8117 |
| Gujarati | 14 | 0.7857 | 0.7570 |
| Hindi | 13 | 1.0000 | 1.0000 |
| Kannada | 13 | 0.9231 | 0.9179 |
| Malayalam | 13 | 1.0000 | 1.0000 |
| Marathi | 14 | 0.9286 | 0.9190 |
| Persian | 21 | 0.9524 | 0.9516 |
| Punjabi | 13 | 0.9231 | 0.9128 |
| Tamil | 13 | 0.9231 | 0.9128 |
| Telugu | 13 | 0.8462 | 0.7949 |
| Turkish | 21 | 0.9524 | 0.9516 |

## Target: `priority`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.8174 | 0.8212 | 0.8174 | 0.8166 | 0.7812 |
| Multinomial Naive Bayes | 0.6703 | 0.7015 | 0.6703 | 0.6686 | 0.5310 |
| Support Vector Machine | 0.8320 | 0.8344 | 0.8320 | 0.8302 | 0.8115 |
| Random Forest | 0.8490 | 0.8599 | 0.8490 | 0.8439 | 0.7712 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.8391
- **Precision (Weighted):** 0.8519
- **Recall (Weighted):** 0.8391
- **F1-Score (Weighted):** 0.8309
- **F1-Score (Macro):** 0.7912

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Critical       1.00      0.38      0.55        97
        High       0.87      0.78      0.82       527
         Low       0.93      0.91      0.92        87
      Medium       0.80      0.96      0.87       588

    accuracy                           0.84      1299
   macro avg       0.90      0.76      0.79      1299
weighted avg       0.85      0.84      0.83      1299
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 13 | 1.0000 | 1.0000 |
| English | 1138 | 0.8225 | 0.8076 |
| Gujarati | 14 | 1.0000 | 1.0000 |
| Hindi | 13 | 0.9231 | 0.9251 |
| Kannada | 13 | 0.9231 | 0.9179 |
| Malayalam | 13 | 0.9231 | 0.9145 |
| Marathi | 14 | 1.0000 | 1.0000 |
| Persian | 21 | 0.9048 | 0.9111 |
| Punjabi | 13 | 1.0000 | 1.0000 |
| Tamil | 13 | 0.9231 | 0.9209 |
| Telugu | 13 | 0.9231 | 0.9145 |
| Turkish | 21 | 1.0000 | 1.0000 |

## Target: `sentiment`

**Selected Best Model (by Validation Weighted F1):** `Support Vector Machine`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.9715 | 0.9754 | 0.9715 | 0.9730 | 0.8230 |
| Multinomial Naive Bayes | 0.8806 | 0.9238 | 0.8806 | 0.8989 | 0.5611 |
| Support Vector Machine | 0.9777 | 0.9760 | 0.9777 | 0.9764 | 0.8328 |
| Random Forest | 0.9707 | 0.9679 | 0.9707 | 0.9689 | 0.7795 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.9808
- **Precision (Weighted):** 0.9798
- **Recall (Weighted):** 0.9808
- **F1-Score (Weighted):** 0.9800
- **F1-Score (Macro):** 0.8898

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Negative       0.99      1.00      0.99      1188
     Neutral       0.88      0.77      0.82        56
    Positive       0.90      0.82      0.86        55

    accuracy                           0.98      1299
   macro avg       0.92      0.86      0.89      1299
weighted avg       0.98      0.98      0.98      1299
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 13 | 1.0000 | 1.0000 |
| English | 1138 | 0.9815 | 0.9798 |
| Gujarati | 14 | 1.0000 | 1.0000 |
| Hindi | 13 | 0.8462 | 0.8379 |
| Kannada | 13 | 1.0000 | 1.0000 |
| Malayalam | 13 | 1.0000 | 1.0000 |
| Marathi | 14 | 1.0000 | 1.0000 |
| Persian | 21 | 1.0000 | 1.0000 |
| Punjabi | 13 | 0.9231 | 0.9183 |
| Tamil | 13 | 0.9231 | 0.9179 |
| Telugu | 13 | 1.0000 | 1.0000 |
| Turkish | 21 | 1.0000 | 1.0000 |
