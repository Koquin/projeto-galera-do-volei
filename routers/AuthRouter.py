from fastapi import APIRouter
from dtos.DtosLogin import LoginDto
from dtos.DtosRegister import RegisterUserDto
from controllers.AuthenticationController import AuthenticationController

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def registerUser(registerDto: RegisterUserDto):
    print("In Auth Router, method: registerUser, variables: ", registerDto)
    message = await AuthenticationController.registerUser(registerDto)
    return message

@router.post("/login")
async def loginUser(loginDto: LoginDto):
    print("In Auth Router, method: loginUser, variables: ", loginDto)
    token = await AuthenticationController.loginUser(loginDto)
    return {"token": "Bearer " + token}
