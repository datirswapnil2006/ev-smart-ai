# EV Smart AI – Deployment & Operations Guide (Phase 10)

## 1. Running Locally in Antigravity / Windows PowerShell

### Step 1: Configure Environment
Copy `.env.example` to `.env` and set `SECRET_KEY` and `DATABASE_URL` (defaults to local SQLite `backend/ev_smart_ai.db`, or use `mysql+pymysql://ev_user:ev_password@localhost:3306/ev_smart_ai`).

### Step 2: Initialize & Seed Database
```powershell
python backend/training/seed_database.py
```
Default seeded accounts:
- **Admin:** `admin@evsmartai.com` / `Admin@123`
- **Customer:** `aarav@evsmartai.com` / `Customer@123`

### Step 3: Start FastAPI Backend
```powershell
cd backend
uvicorn app.main:app --reload --port 8000
```
API docs available at `http://127.0.0.1:8000/docs`.

### Step 4: Start React Frontend
```powershell
cd frontend
npm run dev
```
Open `http://localhost:5173` in your browser.

---

## 2. MySQL 8.0 Production Setup

1. Execute `docs/database_schema.sql` against your MySQL 8.0 server:
   ```powershell
   mysql -u root -p < docs/database_schema.sql
   ```
2. Set `DATABASE_URL="mysql+pymysql://ev_user:ev_password@localhost:3306/ev_smart_ai"` in `.env`.
3. Run `python backend/training/seed_database.py`.

---

## 3. Docker Compose Deployment

```powershell
docker compose up --build -d
```
- Frontend (Nginx): `http://localhost`
- Backend (FastAPI): `http://localhost:8000/docs`
- MySQL 8.0: `localhost:3306`

---

## 4. Backups, Logging & Model Versioning

- **Database Backups:** Schedule `mysqldump -u ev_user -p ev_smart_ai > backup_$(date +%F).sql`.
- **Model Versioning:** Retrain via `python backend/training/train_model.py`, which updates `backend/saved_models/*.joblib` and stamps `trained_at_utc` in `backend/saved_models/model_metadata.json`.
- **Rate Limiting:** Configured via `RateLimitMiddleware` on `/api/chat` and `/api/auth` (`RATE_LIMIT_MAX_REQUESTS`, `RATE_LIMIT_WINDOW_SECONDS`).
