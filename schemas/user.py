from pydantic import BaseModel
from pydantic import EmailStr
from typing import Literal


class UserCreate(BaseModel):

    email: EmailStr

    password: str

    role: Literal["candidate", "recruiter"]

class UserLogin(BaseModel):
    email: EmailStr

    password: str

class OTPVerify(BaseModel):
    email: EmailStr
    otp: str

class UserResponse(BaseModel):

    id: int

    email: str

    role: str

    detail: str | None = None
    verification_email_sent: bool | None = None
    verified: bool | None = None
    retry_after_seconds: int | None = None
    access_token: str | None = None
    token_type: str | None = None

    class Config:

        from_attributes = True