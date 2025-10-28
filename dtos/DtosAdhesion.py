from pydantic import BaseModel

class RequestDto(BaseModel):
    id: int
    username: str
    profileLink: str
    matchId: int

class CreateJoinRequestDto(BaseModel):
    matchId: int