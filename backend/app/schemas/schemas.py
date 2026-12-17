from datetime import datetime
from pydantic import BaseModel, Field


class UserRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    email: str = Field(..., min_length=5, max_length=160)
    password: str = Field(..., min_length=6, max_length=128)
    roll_number: str = Field(..., min_length=2, max_length=40)
    department: str = Field(..., min_length=2, max_length=80)
    batch: str = Field(..., min_length=2, max_length=20)


class UserLoginRequest(BaseModel):
    email: str
    password: str


class IDVerifyRequest(BaseModel):
    ocr_name: str = Field(..., description="Name extracted by Google ML Kit on-device OCR")
    ocr_roll_number: str = Field(..., description="Roll number extracted by on-device OCR")
    ocr_department: str = Field(..., description="Department extracted by on-device OCR")


class IDVerifyResponse(BaseModel):
    is_verified: bool
    name_similarity: float
    roll_match: bool
    department_match: bool
    message: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    is_verified: bool


class UserResponse(BaseModel):
    uid: int
    full_name: str
    email: str
    roll_number: str | None
    department: str
    batch: str
    is_verified: bool
    bio: str | None
    followers_count: int
    following_count: int
    created_at: datetime

    model_config = {"from_attributes": True}


class ConfessionCreateRequest(BaseModel):
    content: str = Field(..., min_length=5, max_length=2000)


class ConfessionResponse(BaseModel):
    confession_id: int
    anonymous_handle: str
    avatar_id: str
    content: str
    upvotes: int
    report_count: int
    is_hidden: bool
    created_at: datetime

    model_config = {"from_attributes": True}
