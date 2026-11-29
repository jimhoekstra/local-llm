from pydantic import BaseModel


class ModelArchitecture(BaseModel):
    input_modalities: list[str]
    output_modalities: list[str]


class ModelStatus(BaseModel):
    value: str


class ModelData(BaseModel):
    id: str
    status: ModelStatus
    architecture: ModelArchitecture
    source: str
    context_length: int


class ModelsResponse(BaseModel):
    data: list[ModelData]
