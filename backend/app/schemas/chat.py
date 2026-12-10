
from typing import Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: Optional[str] = Field(
        default=None,
        max_length=100
    )

    message: str = Field(
        min_length=1,
        max_length=2000
    )
