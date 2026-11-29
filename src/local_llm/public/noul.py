from local_llm.constants import Model
from local_llm.models.systemone import NoulQuestion, NoulAnswer, Usage
from local_llm.endpoints.systemone import call_systemone_endpoint


def noul(
    state: str,
    instructions: str,
    model: Model = Model.CLEF_FLASH,
) -> tuple[float, Usage]:
    question = NoulQuestion(
        instructions=instructions,
    )
    response = call_systemone_endpoint(
        state=state,
        questions={"question": question},
        model=model,
    )
    noul_answer = response.answers["question"]
    assert isinstance(noul_answer, NoulAnswer)
    return noul_answer.noul, response.usage
