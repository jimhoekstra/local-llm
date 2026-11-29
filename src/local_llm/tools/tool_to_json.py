from local_llm.models.completions import Tool


def tool_to_json(tool: Tool) -> dict:
    tool_as_json = {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": f"{tool.description} This tool returns: {tool.return_description}",
            "parameters": {
                "type": "object",
                "properties": {
                    arg.name: {
                        "type": arg.type,
                        "description": arg.description,
                        **(
                            ({"items": {"type": arg.items}})
                            if arg.items is not None
                            else {}
                        ),
                    }
                    for arg in tool.arguments
                },
                "required": [arg.name for arg in tool.arguments if arg.required],
            },
        },
    }
    return tool_as_json
