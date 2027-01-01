# EV Smart AI – Model Evaluation Report (Phase 3)

**Generated At (UTC):** 2027-01-01T03:30:12.637451+00:00  
**Dataset:** `backend/datasets/ev_training_dataset.csv` (7282 records)  
**Split Sizes:** Train = 5096, Validation = 1093, Test = 1093  
**TF-IDF Feature Count:** 40000

> **Note:** All metrics below are observed directly from the validation and held-out test splits of the user-provided CSV datasets (`ev_app_support_tickets.csv` and `complaints.csv`).

## Target: `category`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7109 | 0.7151 | 0.7109 | 0.7102 | 0.7129 |
| Multinomial Naive Bayes | 0.5416 | 0.5524 | 0.5416 | 0.5384 | 0.5420 |
| Support Vector Machine | 0.7219 | 0.7242 | 0.7219 | 0.7209 | 0.7233 |
| Random Forest | 0.7859 | 0.7988 | 0.7859 | 0.7865 | 0.7875 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.7850
- **Precision (Weighted):** 0.8046
- **Recall (Weighted):** 0.7850
- **F1-Score (Weighted):** 0.7869
- **F1-Score (Macro):** 0.7889

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

                 Battery Issues       0.89      0.71      0.79       182
                Charging Issues       0.99      0.72      0.83       185
            Payment and Billing       0.69      0.68      0.69       182
        Service and Maintenance       0.63      0.83      0.72       180
Software and Application Issues       0.75      0.81      0.78       198
            Vehicle Performance       0.89      0.97      0.93       166

                       accuracy                           0.78      1093
                      macro avg       0.81      0.79      0.79      1093
                   weighted avg       0.80      0.78      0.79      1093
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| English | 1093 | 0.7850 | 0.7869 |

## Target: `priority`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.8280 | 0.8305 | 0.8280 | 0.8274 | 0.6757 |
| Multinomial Naive Bayes | 0.6972 | 0.7128 | 0.6972 | 0.6827 | 0.3752 |
| Support Vector Machine | 0.8390 | 0.8371 | 0.8390 | 0.8313 | 0.5392 |
| Random Forest | 0.8554 | 0.8645 | 0.8554 | 0.8423 | 0.6027 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.8618
- **Precision (Weighted):** 0.8687
- **Recall (Weighted):** 0.8618
- **F1-Score (Weighted):** 0.8511
- **F1-Score (Macro):** 0.5322

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Critical       1.00      0.23      0.38        52
        High       0.89      0.82      0.86       466
         Low       0.00      0.00      0.00         5
      Medium       0.84      0.96      0.90       570

    accuracy                           0.86      1093
   macro avg       0.68      0.50      0.53      1093
weighted avg       0.87      0.86      0.85      1093
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| English | 1093 | 0.8618 | 0.8511 |

## Target: `sentiment`

**Selected Best Model (by Validation Weighted F1):** `Random Forest`

### Validation Set Model Comparison

| Algorithm | Accuracy | Precision (W) | Recall (W) | F1 (Weighted) | F1 (Macro) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.9890 | 0.9904 | 0.9890 | 0.9897 | 0.6878 |
| Multinomial Naive Bayes | 0.9844 | 0.9827 | 0.9844 | 0.9805 | 0.5312 |
| Support Vector Machine | 0.9890 | 0.9900 | 0.9890 | 0.9895 | 0.6664 |
| Random Forest | 0.9899 | 0.9910 | 0.9899 | 0.9903 | 0.7037 |

### Held-Out Test Set Performance (Selected Model)

- **Accuracy:** 0.9881
- **Precision (Weighted):** 0.9888
- **Recall (Weighted):** 0.9881
- **F1-Score (Weighted):** 0.9883
- **F1-Score (Macro):** 0.6394

#### Classification Report (Test Set)

```text
precision    recall  f1-score   support

    Negative       1.00      1.00      1.00      1074
     Neutral       0.42      0.56      0.48         9
    Positive       0.50      0.40      0.44        10

    accuracy                           0.99      1093
   macro avg       0.64      0.65      0.64      1093
weighted avg       0.99      0.99      0.99      1093
```

#### Language-Wise Test Performance

| Language | Samples | Accuracy | F1 (Weighted) |
|---|---:|---:|---:|
| English | 1093 | 0.9881 | 0.9883 |
