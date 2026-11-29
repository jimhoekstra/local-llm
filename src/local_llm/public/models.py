from local_llm.constants import Model
from local_llm.endpoints.models import get_loaded_models, load_model, unload_model


def ensure_model_is_loaded(model: Model) -> None:
    loaded_models = get_loaded_models()
    for loaded_model in loaded_models:
        if loaded_model == model:
            continue
        else:
            print(f"Unloading: {loaded_model}")
            unload_model(model=loaded_model)
    
    if model not in loaded_models:
        print(f"Loading: {model}")
        load_model(model=model)
