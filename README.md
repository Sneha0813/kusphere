# KUsphere — Verified Campus Community Platform

**KUsphere** is a closed-loop, verified mobile ecosystem built for **Kathmandu University (KU)** students, combining a visual media feed, department-wise threaded discussions, an NLP-moderated anonymous confession board, a campus marketplace, and real-time 1-on-1 direct messaging.

---

## Repository Structure

```text
kusphere/
├── docs/                      # Proposal PDFs, DOCX, diagrams, and SRS
├── pictures/                  # Reference screenshots & campus assets
├── backend/                   # Python FastAPI + PostgreSQL server
├── mobile/                    # Flutter Android application
├── .gitignore                 # Ignores .env, venv/, build/, .dart_tool/
├── PROJECT_OVERVIEW.md        # Master project blueprint & schema
└── README.md                  # Team setup & workflow guide
```

---

## Git & Team Workflow

1. **Never push directly to `main`.**
2. **Branch per feature:**
   ```bash
   git checkout dev
   git pull origin dev
   git checkout -b feature/<name>-<module>
   ```
3. **Merge into `dev`** via Pull Requests after testing.

---

## Local Development Setup

### Backend (`backend/`)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8080
```
* Interactive API Docs (Swagger UI): `http://127.0.0.1:8080/docs`
* Run tests:
  ```powershell
  pytest -v
  ```

### Mobile (`mobile/`)
```powershell
cd mobile
flutter pub get
flutter run
```
