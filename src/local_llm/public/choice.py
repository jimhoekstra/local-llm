from local_llm.constants import Model
from local_llm.models.systemone import ChoiceQuestion, ChoiceAnswer, Usage
from local_llm.endpoints.systemone import call_systemone_endpoint


def choice(
    state: str,
    instructions: str,
    choices: dict[str, str | None],
    model: Model = Model.CLEF_FLASH,
) -> tuple[ChoiceAnswer, Usage]:
    question = ChoiceQuestion(
        instructions=instructions,
        criteria=choices,
    )
    response = call_systemone_endpoint(
        state=state,
        questions={"question": question},
        model=model,
    )
    choice_answer = response.answers["question"]
    assert isinstance(choice_answer, ChoiceAnswer)
    return choice_answer, response.usage
