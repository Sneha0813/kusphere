from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.db.database import get_db
from app.models.models import User
from app.schemas.schemas import (
    IDVerifyRequest,
    IDVerifyResponse,
    TokenResponse,
    UserLoginRequest,
    UserRegisterRequest,
    UserResponse,
)
from app.services.id_verification import validate_campus_email, verify_student_id_match

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication & ID Verification"])
bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    """Resolve the authenticated user from a Bearer JWT access token."""
    try:
        payload = decode_token(credentials.credentials)
        if payload.get("type") != "access":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
        uid = int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError) as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token") from exc

    user = db.query(User).filter(User.uid == uid).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_student(payload: UserRegisterRequest, db: Session = Depends(get_db)) -> User:
    """Register a new KU student using a verified campus email domain."""
    if not validate_campus_email(payload.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only @ku.edu.np or @student.ku.edu.np email addresses are permitted.",
        )

    existing = db.query(User).filter(User.email == payload.email.lower()).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this campus email already exists.",
        )

    user = User(
        full_name=payload.full_name.strip(),
        email=payload.email.strip().lower(),
        password_hash=hash_password(payload.password),
        roll_number=payload.roll_number.strip(),
        department=payload.department.strip(),
        batch=payload.batch.strip(),
        is_verified=False,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=TokenResponse)
def login_student(payload: UserLoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
    """Authenticate a student and return JWT access + refresh tokens."""
    user = db.query(User).filter(User.email == payload.email.strip().lower()).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    return TokenResponse(
        access_token=create_access_token(user.uid, {"email": user.email, "is_verified": user.is_verified}),
        refresh_token=create_refresh_token(user.uid),
        is_verified=user.is_verified,
    )


@router.post("/verify-id", response_model=IDVerifyResponse)
def verify_id_card(
    payload: IDVerifyRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> IDVerifyResponse:
    """Match on-device Google ML Kit OCR output against the student's registration details."""
    result = verify_student_id_match(
        registered_name=current_user.full_name,
        registered_roll=current_user.roll_number or "",
        registered_dept=current_user.department,
        ocr_name=payload.ocr_name,
        ocr_roll=payload.ocr_roll_number,
        ocr_dept=payload.ocr_department,
    )

    if result.is_verified and not current_user.is_verified:
        current_user.is_verified = True
        db.add(current_user)
        db.commit()

    return IDVerifyResponse(
        is_verified=result.is_verified,
        name_similarity=result.name_similarity,
        roll_match=result.roll_match,
        department_match=result.department_match,
        message=result.message,
    )


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)) -> User:
    """Return the currently authenticated user's profile."""
    return current_user
