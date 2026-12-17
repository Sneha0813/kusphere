import re
from dataclasses import dataclass
from difflib import SequenceMatcher

from app.core.config import get_settings


def normalize_text(value: str) -> str:
    """Normalize case, spacing, and punctuation for OCR comparison."""
    cleaned = re.sub(r"[^a-z0-9\s]", " ", value.lower())
    return re.sub(r"\s+", " ", cleaned).strip()


def validate_campus_email(email: str) -> bool:
    """Check whether an email belongs to an allowed KU campus domain."""
    if "@" not in email:
        return False
    domain = email.rsplit("@", 1)[1].strip().lower()
    return domain in get_settings().email_domain_list


@dataclass
class VerificationResult:
    is_verified: bool
    name_similarity: float
    roll_match: bool
    department_match: bool
    message: str


def verify_student_id_match(
    registered_name: str,
    registered_roll: str,
    registered_dept: str,
    ocr_name: str,
    ocr_roll: str,
    ocr_dept: str,
) -> VerificationResult:
    """
    Compare registration details against on-device Google ML Kit OCR output.
    Roll number and department must match after normalization; name must meet
    the configured similarity threshold.
    """
    settings = get_settings()

    norm_reg_name = normalize_text(registered_name)
    norm_ocr_name = normalize_text(ocr_name)
    name_similarity = SequenceMatcher(None, norm_reg_name, norm_ocr_name).ratio()

    norm_reg_roll = normalize_text(registered_roll).replace(" ", "")
    norm_ocr_roll = normalize_text(ocr_roll).replace(" ", "")
    roll_match = bool(norm_reg_roll) and (norm_reg_roll == norm_ocr_roll)

    norm_reg_dept = normalize_text(registered_dept)
    norm_ocr_dept = normalize_text(ocr_dept)
    dept_match = bool(norm_reg_dept) and (
        norm_reg_dept == norm_ocr_dept
        or norm_reg_dept in norm_ocr_dept
        or norm_ocr_dept in norm_reg_dept
    )

    is_verified = (
        roll_match
        and dept_match
        and name_similarity >= settings.id_name_similarity_threshold
    )

    if is_verified:
        message = "Student ID verified successfully. Verified badge granted."
    else:
        reasons = []
        if not roll_match:
            reasons.append("roll number mismatch")
        if not dept_match:
            reasons.append("department mismatch")
        if name_similarity < settings.id_name_similarity_threshold:
            reasons.append(f"name similarity too low ({name_similarity:.2f})")
        message = "Verification failed (" + ", ".join(reasons) + "). Please retake a clearer photo."

    return VerificationResult(
        is_verified=is_verified,
        name_similarity=round(name_similarity, 3),
        roll_match=roll_match,
        department_match=dept_match,
        message=message,
    )
