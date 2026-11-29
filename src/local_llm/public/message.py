from local_llm.models.completions import Message


def build_message(role: str, message: str) -> Message:
    return Message(
        role=role,
        content=message,
    )
