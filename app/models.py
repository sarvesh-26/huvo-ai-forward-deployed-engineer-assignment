from typing import Literal, Optional
from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=4000)
class ChatResponse(BaseModel):
    session_id: str
    reply: str
    memory: dict
class BookingRequest(BaseModel):
    session_id: str
    date: str
    time: str
class BookingResponse(BaseModel):
    status: Literal["confirmed", "failed"]
    message: str
    confirmation_id: Optional[str] = None
class AnalyticsResponse(BaseModel):
    session_id: str
    analytics: dict
