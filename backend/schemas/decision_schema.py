from pydantic import BaseModel
from typing import Optional


class ApproveRequest(BaseModel):
    comments: Optional[str] = "Verified and approved"


class RejectRequest(BaseModel):
    comments: str