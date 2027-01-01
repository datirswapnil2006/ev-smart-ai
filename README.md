# EV SMART AI – Intelligent Electric Vehicle Customer Support System

A full-stack, multilingual Electric Vehicle (EV) customer support platform powered **exclusively by custom-trained Machine Learning models** (Scikit-learn, TF-IDF word & character n-grams, Logistic Regression & Calibrated LinearSVC) — with **zero external LLM APIs**.

## Quick Start (Local / Antigravity)

1. **Seed Database (SQLite local dev or MySQL via `.env`):**
   ```powershell
   python backend/training/seed_database.py
   ```
   Seeded accounts:
   - Admin: `admin@evsmartai.com` / `Admin@123`
   - Customer: `aarav@evsmartai.com` / `Customer@123`

2. **Start FastAPI Backend:**
   ```powershell
   cd backend
   uvicorn app.main:app --reload --port 8000
   ```

3. **Start React Frontend:**
   ```powershell
   cd frontend
   npm run dev
   ```
   Open `http://localhost:5173`.

4. **Run All Tests:**
   ```powershell
   python -m pytest backend/tests/ -v
   ```

5. **Docker Compose (MySQL + Backend + Frontend):**
   ```powershell
   docker compose up --build -d
   ```

## Documentation
- [PHASE_STATUS.md](./PHASE_STATUS.md) — 10-phase completion tracker
- [docs/data_dictionary.md](./docs/data_dictionary.md) & [docs/dataset_quality_report.md](./docs/dataset_quality_report.md)
- [docs/preprocessing_documentation.md](./docs/preprocessing_documentation.md)
- [docs/model_evaluation_report.md](./docs/model_evaluation_report.md)
- [docs/prediction_test_report.md](./docs/prediction_test_report.md)
- [docs/multilingual_evaluation_report.md](./docs/multilingual_evaluation_report.md)
- [docs/database_schema.sql](./docs/database_schema.sql)
- [docs/deployment_guide.md](./docs/deployment_guide.md)
