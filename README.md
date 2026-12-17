# KUsphere — Verified Campus Community Platform

**KUsphere** is a closed-loop, verified mobile ecosystem built for **Kathmandu University (KU)** students, combining a visual media feed, department-wise threaded discussions, an NLP-moderated anonymous confession board, a campus marketplace, and real-time 1-on-1 direct messaging.

---

## Repository Structure

```text
kusphere/
├── backend/                   # Python FastAPI + SQLAlchemy server
├── mobile/                    # Flutter Android application
├── .gitignore
└── README.md
```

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
