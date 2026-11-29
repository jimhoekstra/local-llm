import requests

from local_llm.constants import MODELS_URL, LOAD_MODEL_URL, UNLOAD_MODEL_URL
from local_llm.models.models import ModelsResponse


def call_models_endpoint() -> ModelsResponse:
    response = requests.get(url=MODELS_URL)
    response.raise_for_status()
    response_json = response.json()
    parsed_response = ModelsResponse.model_validate(response_json)
    return parsed_response


def get_loaded_models() -> list[str]:
    models = call_models_endpoint()
    loaded_models = [model for model in models.data if model.status.value == "loaded"]
    loaded_model_ids = [model.id for model in loaded_models]
    return loaded_model_ids


def load_model(model: str) -> None:
    response = requests.post(
        url=LOAD_MODEL_URL,
        json={"model": model},
        headers={"Connection": "close"}
    )
    response.raise_for_status()
    response_json = response.json()
    assert response_json["success"]


def unload_model(model: str) -> None:
    response = requests.post(
        url=UNLOAD_MODEL_URL,
        json={"model": model},
        headers={"Connection": "close"}
    )
    response.raise_for_status()
    response_json = response.json()
    assert response_json["success"]
