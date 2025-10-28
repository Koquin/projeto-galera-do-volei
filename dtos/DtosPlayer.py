from pydantic import BaseModel

class PlayerResumedDto(BaseModel):
    id: int
    username: str
    primaryRole: int
    secondaryRole: int

class MatchPlayersDto(BaseModel):
    id: int
    username: str
    age: int
    gender: int
    primaryRole: int
    secondaryRole: int