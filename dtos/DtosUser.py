from pydantic import BaseModel

class UserProfileDto(BaseModel):
    id: int
    username: str
    email: str
    age: int
    gender: int
    mainRole: int
    secondaryRole: int

class UserDataEditDto(BaseModel):
    username: str = None
    email: str = None
    gender: int = None
    password: str = None
    age: int = None
    mainRole: int = None
    secondaryRole: int = None