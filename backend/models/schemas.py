from typing import Any

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str = Field(..., max_length=50)
    message: str = Field(..., max_length=50000)


class ChatRequest(BaseModel):
    user_message: str = Field(..., min_length=1, max_length=10000)
    chat_history: list[ChatMessage]
    language: str = Field(default="en", max_length=10)
    document_analysis: dict[str, Any] | None = None


class ChatResponse(BaseModel):
    response: str


class ContactRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: str = Field(..., max_length=320)
    subject: str = Field(..., min_length=1, max_length=500)
    message: str = Field(..., min_length=10, max_length=10000)


class DocumentGenerationRequest(BaseModel):
    effective_date: str = Field(..., max_length=100)
    party_one_name: str = Field(..., max_length=500)
    party_two_name: str = Field(..., max_length=500)
    consideration_amount: str = Field(..., max_length=500)
    jurisdiction: str = Field(..., max_length=200)
