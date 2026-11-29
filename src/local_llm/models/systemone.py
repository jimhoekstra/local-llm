from pydantic import BaseModel


class NoulQuestion(BaseModel):
    type: str = "noul"
    instructions: str


class ChoiceQuestion(BaseModel):
    type: str = "choice"
    instructions: str
    criteria: dict[str, str | None]


class ScoreQuestion(BaseModel):
    type: str = "score"
    instructions: str
    critera: list[str]


class NoulAnswer(BaseModel):
    type: str
    noul: float


class ChoiceAnswer(BaseModel):
    type: str
    choice: str
    probabilities: dict[str, float]
    confidence: float


class Usage(BaseModel):
    input_tokens: int
    output_tokens: int


class SystemoneResponse(BaseModel):
    model: str
    answers: dict[str, NoulAnswer | ChoiceAnswer]
    usage: Usage
