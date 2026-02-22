"""
Pydantic models for FastAPI request / response schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):
    """Request body for the /chat endpoint."""
    question: str = Field(..., min_length=1, description="The user's question")
    session_id: Optional[str] = Field(
        None,
        description="Optional session ID to continue a conversation. "
                    "If omitted, a new session is created.",
    )


class SourceDocument(BaseModel):
    content: str
    source: str


class ChatResponse(BaseModel):
    """Response body for the /chat endpoint."""
    session_id: str
    question: str
    answer: str
    sources: list[SourceDocument]


class HistoryMessage(BaseModel):
    role: str
    content: str
    timestamp: str


class HistoryResponse(BaseModel):
    """Response body for the /history endpoint."""
    session_id: str
    created_at: str
    message_count: int
    history: list[HistoryMessage]


class SessionInfo(BaseModel):
    session_id: str
    created_at: str
    message_count: int


class HealthResponse(BaseModel):
    status: str
    model: str
    vectorstore: str


class IngestResponse(BaseModel):
    status: str
    documents_loaded: int
    chunks_created: int
