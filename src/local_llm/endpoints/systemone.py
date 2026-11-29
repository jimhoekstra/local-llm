import requests

from local_llm.models.systemone import (
    NoulQuestion,
    ChoiceQuestion,
    ScoreQuestion,
    SystemoneResponse,
)
from local_llm.constants import SYSTEMONE_URL, Model
from local_llm.public.models import ensure_model_is_loaded


type Question = NoulQuestion | ChoiceQuestion | ScoreQuestion


def call_systemone_endpoint(
    state: str,
    questions: dict[str, Question],
    model: Model = Model.CLEF_FLASH,
) -> SystemoneResponse:
    ensure_model_is_loaded(model=model)

    response = requests.post(
        url=SYSTEMONE_URL,
        json={
            "model": model,
            "state": state,
            "questions": {
                name: question.model_dump() for name, question in questions.items()
            },
        },
    )
    response.raise_for_status()
    response_json = response.json()
    parsed_response = SystemoneResponse.model_validate(response_json)
    return parsed_response
