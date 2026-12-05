from typing import Callable

from local_llm.models.completions import Tool, ToolArgument


def build_string_tool_argument(
    name: str, 
    description: str, 
    required: bool = True,
) -> ToolArgument:
    return ToolArgument(
        name=name,
        description=description,
        type="string",
        required=required,
    )


def build_tool(
    name: str,
    description: str,
    return_description: str,
    arguments: list[ToolArgument],
    resolver: Callable[..., str],
) -> Tool:
    return Tool(
        name=name,
        description=description,
        return_description=return_description,
        arguments=arguments,
        resolver=resolver,
    )
