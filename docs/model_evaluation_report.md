# EV Smart AI – Model Evaluation Report (Phase 3)

**Generated At (UTC):** 2027-01-01T07:00:59.833328+00:00  
**Dataset:** `backend/datasets/ev_training_dataset.csv` (8360 records)  
**Split Sizes:** Train = 5852, Validation = 1254, Test = 1254  
**TF-IDF Feature Count:** 40000

> **Note:** All metrics below are observed directly from the validation and held-out test splits of the user-provided CSV datasets (`ev_app_support_tickets.csv` and `complaints.csv`).

## Target: `category`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7520 | 0.7606 | 0.7520 | 0.7534 | 0.7550 |
| Multinomial Naive Bayes | 0.5917 | 0.6092 | 0.5917 | 0.5924 | 0.5951 |
| Support Vector Machine | 0.7679 | 0.7728 | 0.7679 | 0.7685 | 0.7698 |
| Random Forest | 0.7943 | 0.8042 | 0.7943 | 0.7950 | 0.7962 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.8038
- **Precision (Weighted):** 0.8189
- **Recall (Weighted):** 0.8038
- **F1-Score (Weighted):** 0.8060
- **F1-Score (Macro):** 0.8081

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

                 Battery Issues       0.92      0.75      0.83       209
                Charging Issues       0.96      0.77      0.85       213
            Payment and Billing       0.68      0.71      0.69       211
        Service and Maintenance       0.66      0.84      0.74       205
Software and Application Issues       0.77      0.80      0.79       224
            Vehicle Performance       0.92      0.98      0.95       192

                       accuracy                           0.80      1254
                      macro avg       0.82      0.81      0.81      1254
                   weighted avg       0.82      0.80      0.81      1254
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 14 | 1.0000 | 1.0000 |
| English | 1093 | 0.7823 | 0.7853 |
| Gujarati | 15 | 0.8667 | 0.8556 |
| Hindi | 12 | 0.8333 | 0.7778 |
| Kannada | 13 | 1.0000 | 1.0000 |
| Malayalam | 12 | 1.0000 | 1.0000 |
| Marathi | 15 | 1.0000 | 1.0000 |
| Persian | 21 | 1.0000 | 1.0000 |
| Punjabi | 12 | 1.0000 | 1.0000 |
| Tamil | 13 | 1.0000 | 1.0000 |
| Telugu | 13 | 0.9231 | 0.9179 |
| Turkish | 21 | 0.8571 | 0.8421 |

## Target: `priority`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.8110 | 0.8131 | 0.8110 | 0.8105 | 0.7806 |
| Multinomial Naive Bayes | 0.6715 | 0.7006 | 0.6715 | 0.6643 | 0.5343 |
| Support Vector Machine | 0.8437 | 0.8474 | 0.8437 | 0.8416 | 0.8344 |
| Random Forest | 0.8581 | 0.8666 | 0.8581 | 0.8527 | 0.8132 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.8541
- **Precision (Weighted):** 0.8627
- **Recall (Weighted):** 0.8541
- **F1-Score (Weighted):** 0.8470
- **F1-Score (Macro):** 0.8065

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Critical       0.97      0.41      0.58        93
        High       0.88      0.82      0.85       522
         Low       0.94      0.91      0.92        64
      Medium       0.82      0.95      0.88       575

    accuracy                           0.85      1254
   macro avg       0.90      0.77      0.81      1254
weighted avg       0.86      0.85      0.85      1254
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 14 | 1.0000 | 1.0000 |
| English | 1093 | 0.8381 | 0.8217 |
| Gujarati | 15 | 0.9333 | 0.9323 |
| Hindi | 12 | 0.9167 | 0.9121 |
| Kannada | 13 | 1.0000 | 1.0000 |
| Malayalam | 12 | 0.9167 | 0.9121 |
| Marathi | 15 | 0.9333 | 0.9026 |
| Persian | 21 | 1.0000 | 1.0000 |
| Punjabi | 12 | 1.0000 | 1.0000 |
| Tamil | 13 | 1.0000 | 1.0000 |
| Telugu | 13 | 0.9231 | 0.8889 |
| Turkish | 21 | 0.9524 | 0.9513 |

## Target: `sentiment`

**Selected Best Model (by Validation Weighted F1):** `Support Vector Machine`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.9777 | 0.9827 | 0.9777 | 0.9793 | 0.8571 |
| Multinomial Naive Bayes | 0.8971 | 0.9429 | 0.8971 | 0.9148 | 0.6285 |
| Support Vector Machine | 0.9904 | 0.9909 | 0.9904 | 0.9903 | 0.9110 |
| Random Forest | 0.9769 | 0.9754 | 0.9769 | 0.9752 | 0.8198 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.9888
- **Precision (Weighted):** 0.9891
- **Recall (Weighted):** 0.9888
- **F1-Score (Weighted):** 0.9890
- **F1-Score (Macro):** 0.8989

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Negative       1.00      1.00      1.00      1169
     Neutral       0.82      0.88      0.85        42
    Positive       0.86      0.84      0.85        43

    accuracy                           0.99      1254
   macro avg       0.89      0.91      0.90      1254
weighted avg       0.99      0.99      0.99      1254
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| Bengali | 14 | 1.0000 | 1.0000 |
| English | 1093 | 0.9872 | 0.9877 |
| Gujarati | 15 | 1.0000 | 1.0000 |
| Hindi | 12 | 1.0000 | 1.0000 |
| Kannada | 13 | 1.0000 | 1.0000 |
| Malayalam | 12 | 1.0000 | 1.0000 |
| Marathi | 15 | 1.0000 | 1.0000 |
| Persian | 21 | 1.0000 | 1.0000 |
| Punjabi | 12 | 1.0000 | 1.0000 |
| Tamil | 13 | 1.0000 | 1.0000 |
| Telugu | 13 | 1.0000 | 1.0000 |
| Turkish | 21 | 1.0000 | 1.0000 |
