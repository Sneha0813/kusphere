from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.database import get_db
from app.models.models import Confession, User
from app.routers.auth import get_current_user
from app.schemas.schemas import ConfessionCreateRequest, ConfessionResponse
from app.services.moderation import check_confession_content, generate_anonymous_identity

router = APIRouter(prefix="/api/v1/confessions", tags=["Anonymous Confessions"])


@router.post("/", response_model=ConfessionResponse, status_code=status.HTTP_201_CREATED)
def create_confession(
    payload: ConfessionCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Confession:
    """
    Publish an anonymous confession after Stage 1 profanity/hate-speech filtering.
    Note: current_user is only checked for verified campus membership; no user ID is stored.
    """
    if not current_user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only verified KU students can post confessions.",
        )

    mod_result = check_confession_content(payload.content)
    if not mod_result.allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=mod_result.reason,
        )

    handle, avatar_id = generate_anonymous_identity()
    confession = Confession(
        anonymous_handle=handle,
        avatar_id=avatar_id,
        content=payload.content.strip(),
    )
    db.add(confession)
    db.commit()
    db.refresh(confession)
    return confession


@router.get("/", response_model=list[ConfessionResponse])
def list_confessions(db: Session = Depends(get_db)) -> list[Confession]:
    """List visible (non-hidden) anonymous confessions newest first."""
    return (
        db.query(Confession)
        .filter(Confession.is_hidden.is_(False))
        .order_by(Confession.created_at.desc())
        .all()
    )


@router.post("/{confession_id}/report", response_model=ConfessionResponse)
def report_confession(
    confession_id: int,
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Confession:
    """
    Stage 2 moderation: increment report count and auto-hide when threshold (>= 5) is reached.
    """
    confession = db.query(Confession).filter(Confession.confession_id == confession_id).first()
    if not confession:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Confession not found.")

    confession.report_count += 1
    if confession.report_count >= get_settings().confession_report_threshold:
        confession.is_hidden = True

    db.add(confession)
    db.commit()
    db.refresh(confession)
    return confession
