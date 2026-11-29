from typing import Iterable

from local_llm.constants import Model
from local_llm.models.completions import (
    Message,
    Tool,
    FinishReason,
    Tool
)
from local_llm.tools import call_tool
from local_llm.endpoints.completions import call_chat_completions_endpoint


def agent(messages: list[Message], tools: list[Tool], model: Model) -> Iterable[Message]:
    finish_reason = FinishReason.NULL

    while finish_reason != FinishReason.STOP:
        response = call_chat_completions_endpoint(
            messages=messages,
            tools=tools,
            model=model,
        )

        choice = response.choices[0]
        message = choice.message
        yield message
        messages.append(message)

        finish_reason = choice.finish_reason

        if finish_reason == FinishReason.TOOL_CALLS:
            assert message.tool_calls is not None

            for tool_call in message.tool_calls:
                tool_call_result = call_tool(tools=tools, tool_call=tool_call)
                yield tool_call_result
                messages.append(tool_call_result)
