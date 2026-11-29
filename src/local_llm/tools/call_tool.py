import json

from local_llm.models.completions import Tool, ToolCall, Message


def call_tool(tools: list[Tool], tool_call: ToolCall) -> Message:
    function_name = tool_call.function.name
    tool_to_call = next(tool for tool in tools if tool.name == function_name)
    assert tool_to_call is not None

    args = tool_call.function.arguments
    if args == "":
        parsed_args = {}
    else:
        parsed_args = json.loads(args)
    
    result = tool_to_call.resolver(**parsed_args)

    return Message(
        role="tool",
        tool_call_id=tool_call.id,
        content=result,
    )
