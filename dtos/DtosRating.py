from pydantic import BaseModel

class CreatePlayerRatingDto(BaseModel):
    idRated: int
    nota: int
    avaliacao: str

class PlayerRatingDto(BaseModel):
    id: int
    idRater: int
    nota: int
    avaliacao: str

class RateDto(BaseModel):
    id: int
    idRater: int
    idRated: int
    nota: int
    avaliacao: str