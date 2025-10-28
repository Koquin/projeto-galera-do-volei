from pydantic import BaseModel

class RegisterUserDto(BaseModel):
    username: str
    email:str
    password:str
    age:int
    gender:int
    mainRole:int
    secondaryRole:int
