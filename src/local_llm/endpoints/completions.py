import requests

from local_llm.models.completions import Message, Tool, ChatCompletionsResponse
from local_llm.tools import tool_to_json
from local_llm.constants import CHAT_COMPLETIONS_URL, Model
from local_llm.public import ensure_model_is_loaded


def call_chat_completions_endpoint(
    messages: list[Message],
    tools: list[Tool],
    model: Model,
) -> ChatCompletionsResponse:
    ensure_model_is_loaded(model=model)

    response = requests.post(
        url=CHAT_COMPLETIONS_URL,
        json={
            "model": model,
            "messages": [
                message.model_dump(
                    exclude_none=True,
                    exclude={"reasoning_content"}
                ) for message in messages
            ],
            "tools": [tool_to_json(tool) for tool in tools],
        },
        headers={"Connection": "close"},
    )
    response.raise_for_status()
    response_json = response.json()
    parsed_response = ChatCompletionsResponse.model_validate(response_json)
    return parsed_response
