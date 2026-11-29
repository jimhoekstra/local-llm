from typing import Callable
from enum import StrEnum

from pydantic import BaseModel


class FinishReason(StrEnum):
    STOP = "stop"
    LENGTH = "length"
    TOOL_CALLS = "tool_calls"
    NULL = "null"


class ToolCallFunction(BaseModel):
    name: str
    arguments: str


class ToolCall(BaseModel):
    id: str
    type: str
    function: ToolCallFunction


class Message(BaseModel):
    role: str
    tool_call_id: str | None = None
    content: str
    reasoning_content: str | None = None
    tool_calls: list[ToolCall] | None = None


class ToolArgument(BaseModel):
    name: str
    description: str
    type: str
    items: str | None = None
    required: bool = True


class Tool(BaseModel):
    name: str
    description: str
    return_description: str
    arguments: list[ToolArgument]
    resolver: Callable[..., str]
    requires_approval: bool = False


class Timings(BaseModel):
    cache_n: int
    prompt_n: int
    prompt_ms: float
    prompt_per_token_ms: float
    prompt_per_second: float
    predicted_n: int
    predicted_ms: float
    predicted_per_token_ms: float
    predicted_per_second: float


class TokenUsage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class Choice(BaseModel):
    finish_reason: FinishReason
    index: int
    message: Message


class ChatCompletionsResponse(BaseModel):
    choices: list[Choice]
    created: int
    model: str
    system_fingerprint: str
    usage: TokenUsage
    timings: Timings
