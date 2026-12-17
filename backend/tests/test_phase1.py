import os
import sys

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Ensure backend/ is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.db.database import Base, get_db
from app.main import app


@pytest.fixture()
def client(tmp_path):
    db_file = tmp_path / "test_kusphere.db"
    engine = create_engine(f"sqlite:///{db_file}", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_health_check(client: TestClient):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_all_10_tables_created():
    expected_tables = {
        "users",
        "posts",
        "post_comments",
        "threads",
        "thread_comments",
        "confessions",
        "marketplace_items",
        "chat_rooms",
        "messages",
        "follows",
    }
    assert expected_tables.issubset(set(Base.metadata.tables.keys()))
    # Verify anonymity: confessions table has no foreign keys to users
    assert len(Base.metadata.tables["confessions"].foreign_keys) == 0


def test_campus_email_restriction_and_id_verification(client: TestClient):
    # Non-KU email must be rejected
    bad_reg = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Sneha Puri",
            "email": "sneha@gmail.com",
            "password": "password123",
            "roll_number": "039167-25",
            "department": "DoCSE",
            "batch": "2025",
        },
    )
    assert bad_reg.status_code == 400

    # Valid KU email succeeds
    reg = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Sneha Puri",
            "email": "sneha.puri@student.ku.edu.np",
            "password": "password123",
            "roll_number": "039167-25",
            "department": "DoCSE",
            "batch": "2025",
        },
    )
    assert reg.status_code == 201
    assert reg.json()["is_verified"] is False

    # Login
    login = client.post(
        "/api/v1/auth/login",
        json={"email": "sneha.puri@student.ku.edu.np", "password": "password123"},
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Mismatched ID fails gracefully
    mismatch = client.post(
        "/api/v1/auth/verify-id",
        headers=headers,
        json={"ocr_name": "Sneha Puri", "ocr_roll_number": "999999-25", "ocr_department": "DoCSE"},
    )
    assert mismatch.status_code == 200
    assert mismatch.json()["is_verified"] is False

    # Matching OCR data grants verified badge
    match = client.post(
        "/api/v1/auth/verify-id",
        headers=headers,
        json={"ocr_name": "SNEHA PURI", "ocr_roll_number": "039167-25", "ocr_department": "DoCSE"},
    )
    assert match.status_code == 200
    assert match.json()["is_verified"] is True


def test_confession_moderation_and_auto_hide(client: TestClient):
    # Register + verify user
    client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Subidhi Shrestha",
            "email": "subidhi@student.ku.edu.np",
            "password": "password123",
            "roll_number": "039170-25",
            "department": "DoCSE",
            "batch": "2025",
        },
    )
    token = client.post(
        "/api/v1/auth/login",
        json={"email": "subidhi@student.ku.edu.np", "password": "password123"},
    ).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    client.post(
        "/api/v1/auth/verify-id",
        headers=headers,
        json={"ocr_name": "Subidhi Shrestha", "ocr_roll_number": "039170-25", "ocr_department": "DoCSE"},
    )

    # Stage 1: profanity rejected
    toxic = client.post(
        "/api/v1/confessions/",
        headers=headers,
        json={"content": "This is some shit post"},
    )
    assert toxic.status_code == 400

    # Clean confession succeeds with random alias
    clean = client.post(
        "/api/v1/confessions/",
        headers=headers,
        json={"content": "Library quiet zone during finals is the best!"},
    )
    assert clean.status_code == 201
    cid = clean.json()["confession_id"]
    assert "#" in clean.json()["anonymous_handle"]

    # Stage 2: 5 reports auto-hide confession
    for i in range(5):
        rep = client.post(f"/api/v1/confessions/{cid}/report", headers=headers)
        assert rep.status_code == 200

    assert rep.json()["is_hidden"] is True
    visible = client.get("/api/v1/confessions/").json()
    assert all(item["confession_id"] != cid for item in visible)
