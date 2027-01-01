# EV Smart AI – NLP Preprocessing Documentation (Phase 2)

**Module:** `backend/app/ml/preprocessing.py`  
**Notebook:** `notebooks/text_preprocessing.ipynb`

## 1. Pipeline Stages

1. **Unicode Normalization (`NFC`):** Standardizes combining characters and Indic vowel signs (matras) across Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, and Gurmukhi.
2. **Case Normalization:** Lowercases Latin characters (`English`) without altering Indic scripts.
3. **Punctuation & Whitespace Cleaning:** Strips noisy punctuation while preserving `%`, digits, alphanumeric error codes (e.g., `p0a80`), and all Unicode Indic characters (`\u0900-\u0D7F`). Collapses repeated whitespace.
4. **Language-Aware Stopword Handling:** Applies a domain-safe English stopword list only to English text. Negation words (`not`, `no`, `never`, `cannot`) and EV technical abbreviations (`ev`, `bms`, `soc`, `soh`, `ota`, `ccs2`, `mcb`, `ac`, `dc`, `upi`, `gst`, `kwh`, `kw`, `regen`, `limp`, `p0a80`) are explicitly preserved.
5. **Duplicate & Empty Row Removal:** Drops null/empty messages and deduplicates `ticket_text` before splitting.
6. **TF-IDF Feature Extraction (`FeatureUnion`):**
   - `word_tfidf`: `analyzer="word"`, `ngram_range=(1, 2)`, `min_df=2`, `sublinear_tf=True`, `max_features=15000`.
   - `char_tfidf`: `analyzer="char_wb"`, `ngram_range=(3, 5)`, `min_df=3`, `sublinear_tf=True`, `max_features=25000`.
   - Combining word and character-boundary n-grams enables strong generalization across both English technical terms and morphologically rich Indic scripts.
7. **Stratified Splitting & Leakage Prevention:**
   - Splits data into **70% Train / 15% Validation / 15% Test** stratified by `category × language`.
   - Fits `FeatureUnion` (TF-IDF) and `LabelEncoder`s **exclusively on the training split**, then calls `.transform()` on validation and test splits.
