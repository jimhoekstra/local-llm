from enum import StrEnum


MODELS_URL = "http://localhost:9931/models"
LOAD_MODEL_URL = "http://localhost:9931/models/load"
UNLOAD_MODEL_URL = "http://localhost:9931/models/unload"
CHAT_COMPLETIONS_URL = "http://localhost:9931/v1/chat/completions"
SYSTEMONE_URL = "http://localhost:9931/v1/systemone"


GEMMA4_E4B_ID = "ggml-org/gemma-4-E4B-it-GGUF:Q4_0"
CLEF_FLASH_ID = "ggml-org/Clef-Flash-GGUF:Q4_K_M"


class Model(StrEnum):
    GEMMA4_E4B = GEMMA4_E4B_ID
    CLEF_FLASH = CLEF_FLASH_ID
