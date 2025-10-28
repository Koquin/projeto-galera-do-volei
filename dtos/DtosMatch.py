from pydantic import BaseModel
from datetime import date
from dtos.DtosPlayer import PlayerResumedDto
from dtos.DtosPlayer import MatchPlayersDto
from typing import List

class CreatingMatchDto(BaseModel):
    categoria: int
    preco: float
    local: str
    data: date
    situacao: int

class MatchCreatedDto(BaseModel):
    id: int
    preco: float
    organizador: PlayerResumedDto
    categoria: int
    local: str
    data: date
    situacao: int

class MatchListDto(BaseModel):
    id: int
    organizador: PlayerResumedDto
    categoria: int
    local: str
    data: date
    situacao: int
    jogadores: List[MatchPlayersDto] = []

class MatchDetailsDto(BaseModel):
    id: int
    preco: float
    organizador: PlayerResumedDto
    categoria: int
    local: str
    data: date
    situacao: int
    jogadores: List[MatchPlayersDto] = []